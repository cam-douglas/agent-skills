// Tests for context.mjs and the session events in policy.mjs. Run: node --test scripts/*.test.mjs
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { mkdirSync, mkdtempSync, readFileSync, realpathSync, rmSync, utimesSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";

Object.assign(process.env, { GIT_CONFIG_GLOBAL: "/dev/null", GIT_CONFIG_NOSYSTEM: "1" });
const home = mkdtempSync(join(tmpdir(), "context-home-"));
process.env.AGENTS_HOME = home; // machine memory for these tests; the real ~/.agents is never touched
mkdirSync(join(home, "memory"));
const { contextHook, logSkillUse, stateRoot, stateSummary, updateProjects } = await import("./context.mjs");

const TEMPLATE = fileURLToPath(new URL("../../recording-memory/assets/STATE.md", import.meta.url));
const FILLED = "# STATE\n\n## Objective\nShip the billing page\n\n## Status\nCheckout test failing\n\n## Next actions\n1. Fix the checkout test\n2. Update the docs\n";
const made = [home];
test.after(() => made.forEach((dir) => rmSync(dir, { recursive: true, force: true })));

function makeRepo(state = FILLED) {
  const dir = mkdtempSync(join(tmpdir(), "context-repo-"));
  made.push(dir);
  const git = (...args) => execFileSync("git", args, { cwd: dir, stdio: "ignore" });
  git("init", "-q", "-b", "main");
  writeFileSync(join(dir, "README.md"), "hi\n");
  git("add", "README.md");
  git("-c", "user.email=a@users.noreply.github.com", "-c", "user.name=A", "commit", "-qm", "init");
  if (state !== null) {
    mkdirSync(join(dir, ".agents"));
    writeFileSync(join(dir, ".agents", "STATE.md"), state);
  }
  return realpathSync(dir);
}
const touch = (path, minutesFromNow) => {
  const when = new Date(Date.now() + minutesFromNow * 60_000);
  utimesSync(path, when, when);
};

test("the summary shows the filled-in sections, and says when STATE.md is still the template", () => {
  const repo = makeRepo();
  const text = stateSummary(stateRoot(repo));
  assert.match(text, /Objective: Ship the billing page/);
  assert.match(text, /Next actions: 1\. Fix the checkout test; 2\. Update the docs/);
  assert.match(text, /Before multi-step work/);
  assert.match(stateSummary(stateRoot(repo), "compact"), /just compacted/);
  mkdirSync(join(repo, ".agents", "tasks"));
  writeFileSync(join(repo, ".agents", "tasks", "billing-ui.md"), "## Objective\nBuild the billing UI\n");
  assert.match(stateSummary(stateRoot(repo)), /billing-ui \(Build the billing UI\)/);
  assert.match(stateSummary(stateRoot(makeRepo(readFileSync(TEMPLATE, "utf8")))), /blank template/);
  assert.equal(stateRoot(makeRepo(null)), null, "no STATE.md, no summary");
});

test("a linked worktree uses the main checkout's state", () => {
  const repo = makeRepo();
  const tree = join(realpathSync(mkdtempSync(join(tmpdir(), "context-wt-"))), "wt");
  made.push(tree);
  execFileSync("git", ["worktree", "add", "-q", "-b", "feat", tree], { cwd: repo, stdio: "ignore" });
  assert.equal(stateRoot(tree), repo);
});

test("PROJECTS.md keeps one row per project, latest first, and drops projects that are gone", () => {
  const projects = join(home, "memory", "PROJECTS.md");
  const a = makeRepo();
  const b = makeRepo("## Objective\nSecond | project\n");
  updateProjects(a);
  updateProjects(b);
  let rows = readFileSync(projects, "utf8").split("\n").filter((l) => l.startsWith("| /"));
  assert.ok(rows[0].startsWith(`| ${b} | Second \\| project | – |`), rows[0]);
  assert.equal(rows.filter((r) => r.startsWith(`| ${a} |`)).length, 1);
  assert.equal(updateProjects(b), false, "an unchanged row isn't rewritten");
  rmSync(join(a, ".agents"), { recursive: true });
  updateProjects(b);
  rows = readFileSync(projects, "utf8").split("\n");
  assert.ok(!rows.some((r) => r.startsWith(`| ${a} |`)), "a project without STATE.md is dropped");
});

test("the stop reminder fires when this session changed files and STATE.md fell behind", () => {
  const repo = makeRepo();
  const state = join(repo, ".agents", "STATE.md");
  touch(state, -120);
  const session = { cwd: repo, session_id: `s-${repo}` };
  contextHook({ hook_event_name: "SessionStart", source: "startup", ...session }); // records when the session began
  const stop = (extra = {}) => contextHook({ hook_event_name: "Stop", ...session, ...extra });
  assert.equal(stop(), "", "nothing changed yet");
  writeFileSync(join(repo, "README.md"), "changed\n"); // git ignores a new mtime on unchanged content
  touch(join(repo, "README.md"), 1);
  assert.equal(JSON.parse(stop()).decision, "block");
  assert.equal(stop(), "", "only once per STATE.md version");
  touch(state, 2); // the agent updated its state
  writeFileSync(join(repo, "app.js"), "x\n");
  touch(join(repo, "app.js"), 3);
  assert.equal(stop(), "", "updated this session, and recently");
  touch(join(repo, "app.js"), 40);
  assert.match(JSON.parse(stop()).reason, /update STATE\.md/, "30 minutes of work since the update");
  touch(join(repo, "app.js"), 80);
  assert.equal(stop({ stop_hook_active: true }), "", "never blocks twice in a row");
});

test("Cursor gets its own formats", () => {
  const repo = makeRepo();
  touch(join(repo, ".agents", "STATE.md"), -120);
  const start = JSON.parse(contextHook({ hook_event_name: "sessionStart", workspace_roots: [repo], session_id: "c1" }));
  assert.match(start.additional_context, /Ship the billing page/);
  writeFileSync(join(repo, "README.md"), "changed\n"); // git ignores a new mtime on unchanged content
  touch(join(repo, "README.md"), 1);
  const stop = (extra) => JSON.parse(contextHook({ hook_event_name: "stop", workspace_roots: [repo], conversation_id: "c1", ...extra }));
  assert.deepEqual(stop({ status: "aborted", loop_count: 0 }), {}, "no reminder after an aborted run");
  assert.match(stop({ status: "completed", loop_count: 0 }).followup_message, /STATE\.md/);
  assert.deepEqual(JSON.parse(contextHook({ hook_event_name: "sessionStart", workspace_roots: [makeRepo(null)] })), {});
});

test("skill loads are logged to machine memory", () => {
  const usage = join(home, "memory", "skill-usage.tsv");
  rmSync(usage, { force: true });
  const repo = makeRepo();
  logSkillUse({ hook_event_name: "PreToolUse", cwd: repo, tool_name: "Skill", tool_input: { skill: "recording-memory" } });
  logSkillUse({ hook_event_name: "PreToolUse", cwd: repo, tool_name: "Read", tool_input: { file_path: "/x/skills/committing-safely/SKILL.md" } });
  logSkillUse({ hook_event_name: "PreToolUse", cwd: repo, tool_name: "Read", tool_input: { file_path: "/x/README.md" } });
  logSkillUse({ hook_event_name: "PreToolUse", cwd: repo, tool_name: "Write", tool_input: { file_path: "/x/skills/a/SKILL.md" } });
  logSkillUse({ hook_event_name: "beforeReadFile", workspace_roots: [repo], file_path: "/x/skills/evaluating-skills/SKILL.md" });
  const rows = readFileSync(usage, "utf8").trim().split("\n").map((line) => line.split("\t"));
  assert.deepEqual(rows.map((r) => [r[1], r[3]]), [["recording-memory", "claude-code"], ["committing-safely", "claude-code"], ["evaluating-skills", "cursor"]]);
  assert.match(rows[0][0], /^\d{4}-\d{2}-\d{2}$/);
});

test("policy.mjs routes session events here and logs skill loads", () => {
  const hook = fileURLToPath(new URL("./policy.mjs", import.meta.url));
  const send = (input) => execFileSync(process.execPath, [hook], { input: JSON.stringify(input), encoding: "utf8" }).trim();
  const repo = makeRepo();
  const out = JSON.parse(send({ hook_event_name: "SessionStart", cwd: repo, session_id: "e2e", source: "compact" }));
  assert.equal(out.hookSpecificOutput.hookEventName, "SessionStart");
  assert.match(out.hookSpecificOutput.additionalContext, /just compacted/);
  assert.equal(send({ hook_event_name: "SessionStart", cwd: makeRepo(null), source: "startup" }), "", "no STATE.md, no output");
  assert.equal(send({ hook_event_name: "PreToolUse", cwd: repo, tool_name: "Skill", tool_input: { skill: "tdd" } }), "");
  assert.match(readFileSync(join(home, "memory", "skill-usage.tsv"), "utf8"), /\ttdd\t/);
});
