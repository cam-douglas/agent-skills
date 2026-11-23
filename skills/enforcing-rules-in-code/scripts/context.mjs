// Session hooks: keep each project's state in front of the agent, and log which skills load.
//   SessionStart / sessionStart: add a short summary of .agents/STATE.md to the context, at startup and after
//     compaction, and refresh the machine's PROJECTS.md.
//   Stop / stop: remind the agent to update STATE.md when this session changed files and STATE.md fell behind.
//   logSkillUse: one line per skill load in the machine's skill-usage.tsv, so pruning can use real data.
// policy.mjs calls these. They add context only: a failure here must never block a session or a tool.
import { createHash } from "node:crypto";
import { execFileSync } from "node:child_process";
import { appendFileSync, existsSync, readdirSync, readFileSync, renameSync, statSync, writeFileSync } from "node:fs";
import { homedir, tmpdir } from "node:os";
import { basename, dirname, join } from "node:path";
import { git, repoRoot } from "./shared.mjs";

export const CONTEXT_EVENTS = new Set(["SessionStart", "sessionStart", "Stop", "stop"]);
const LINE_LIMIT = 240; // characters per summary line; the whole summary stays near 150-300 tokens
const STALE_MS = 30 * 60 * 1000; // once STATE.md was updated this session, remind again only after this much more work
const PLACEHOLDER = /<[a-z][^>]*>/i; // template lines such as "<one or two lines>"
const REMINDER =
  "Files in this repo changed after .agents/STATE.md was last updated. If this work changed the objective, status, " +
  "files in use, blockers or next actions, update STATE.md (or your own .agents/tasks/ file) now, as recording-memory " +
  "describes. If it didn't, just stop.";

export const agentsHome = () => process.env.AGENTS_HOME || join(homedir(), ".agents");
const cwdOf = (input) => input.cwd || input.workspace_roots?.[0] || process.cwd();
const clip = (text, n = LINE_LIMIT) => (text.length > n ? `${text.slice(0, n - 1)}…` : text);
const day = (ms) => new Date(ms).toISOString().slice(0, 10);

function mtimeOf(path) {
  try {
    return statSync(path).mtimeMs;
  } catch {
    return 0;
  }
}

/** The checkout whose .agents/STATE.md applies: the main checkout from a linked worktree, else this one. */
export function stateRoot(cwd) {
  const common = git(["rev-parse", "--path-format=absolute", "--git-common-dir"], cwd);
  const candidates = [common && dirname(common), repoRoot(cwd), cwd].filter(Boolean);
  return candidates.find((dir) => existsSync(join(dir, ".agents", "STATE.md"))) ?? null;
}

function taskFiles(root) {
  const dir = join(root, ".agents", "tasks");
  try {
    return readdirSync(dir).filter((name) => name.endsWith(".md")).sort().map((name) => join(dir, name));
  } catch {
    return [];
  }
}

/** {lower-case heading: [filled-in lines]} for the ## sections of a state file, without template placeholders. */
export function readState(text) {
  const out = {};
  let key = null;
  for (const line of text.split("\n")) {
    const heading = /^##\s+(.+?)\s*$/.exec(line);
    if (heading) key = heading[1].toLowerCase();
    else if (key && line.trim() && !PLACEHOLDER.test(line)) (out[key] ??= []).push(line.trim().replace(/^[-*]\s+/, ""));
  }
  return out;
}

/** The text added to the context at session start: objective, status, next actions, blockers and parallel tasks. */
export function stateSummary(root, source = "startup") {
  const file = join(root, ".agents", "STATE.md");
  const state = readState(readFileSync(file, "utf8"));
  const where = `${file} (last changed ${day(mtimeOf(file))})`;
  const lines = [];
  for (const [label, key] of [["Objective", "objective"], ["Status", "status"], ["Next actions", "next actions"], ["Open blockers", "open blockers"]]) {
    if (state[key]) lines.push(clip(`${label}: ${state[key].join("; ")}`));
  }
  const tasks = taskFiles(root).slice(0, 5).map((path) => {
    const objective = readState(readFileSync(path, "utf8")).objective?.join(" ") ?? "no objective yet";
    return `${basename(path, ".md")} (${clip(objective, 80)})`;
  });
  if (tasks.length) lines.push(clip(`Other sessions' tasks in .agents/tasks/: ${tasks.join("; ")}. Write only your own task file.`));
  if (!lines.length) return `This repo has ${where}, still the blank template. Fill it in when multi-step work starts (recording-memory).`;
  const action = source === "compact"
    ? "Context was just compacted: re-read STATE.md and only the files it lists before continuing."
    : "Before multi-step work, read STATE.md and only the files it lists.";
  return [`Project state from ${where}:`, ...lines, action].join("\n");
}

const PROJECTS_HEADER = [
  "# Projects",
  "",
  "Every project on this machine with a `.agents/STATE.md`, the most recently changed first. The session hook keeps",
  "this file current, so change a project's STATE.md rather than this file.",
  "",
  "| Project | Objective | Status | State changed |",
  "|---|---|---|---|",
];

/** Upserts this project's row in ~/.agents/memory/PROJECTS.md. Does nothing until machine memory exists. */
export function updateProjects(root) {
  const file = join(agentsHome(), "memory", "PROJECTS.md");
  if (!existsSync(dirname(file))) return false;
  const stateFile = join(root, ".agents", "STATE.md");
  const state = readState(readFileSync(stateFile, "utf8"));
  const cell = (lines) => clip((lines ?? ["–"]).join(" ").replaceAll("|", "\\|"), 100);
  const row = `| ${root} | ${cell(state.objective)} | ${cell(state.status)} | ${day(mtimeOf(stateFile))} |`;
  const old = existsSync(file) ? readFileSync(file, "utf8") : "";
  const pathOf = (line) => line.slice(2, line.indexOf(" | "));
  const dateOf = (line) => /\| (\d{4}-\d{2}-\d{2}) \|$/.exec(line)?.[1] ?? "";
  const others = old.split("\n").filter((line) =>
    line.startsWith("| ") && !line.startsWith("| Project |") && pathOf(line) !== root &&
    existsSync(join(pathOf(line), ".agents", "STATE.md")));
  const rows = [row, ...others].sort((a, b) => dateOf(b).localeCompare(dateOf(a)));
  const text = [...PROJECTS_HEADER, ...rows, ""].join("\n");
  if (text === old) return false;
  // shortcut: two sessions writing at once can drop one row update; the next session event restores it.
  const tmp = `${file}.${process.pid}.tmp`;
  writeFileSync(tmp, text);
  renameSync(tmp, file);
  return true;
}

function markerPath(input, root) {
  const id = String(input.session_id ?? input.conversation_id ?? root);
  return join(tmpdir(), `agents-session-${createHash("sha256").update(id).digest("hex").slice(0, 16)}.json`);
}

function readMarker(path) {
  try {
    return JSON.parse(readFileSync(path, "utf8"));
  } catch {
    return {};
  }
}

function writeMarker(path, data) {
  try {
    writeFileSync(path, JSON.stringify(data));
  } catch {
    // without a writable temp folder the reminder can repeat; it still never blocks twice in a row
  }
}

/** Files git sees as changed or new in this checkout, relative to its root. */
function changedFiles(top) {
  let out = "";
  try {
    out = execFileSync("git", ["status", "--porcelain", "-z"], { cwd: top, encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] });
  } catch {
    return [];
  }
  const entries = out.split("\0");
  const files = [];
  for (let i = 0; i < entries.length; i += 1) {
    if (entries[i].length < 4) continue;
    files.push(entries[i].slice(3));
    if (/[RC]/.test(entries[i][0])) i += 1; // a rename's next entry is its old path
  }
  return files;
}

/** The reminder text when this session changed files and STATE.md fell behind, else null. At most once per STATE.md version. */
export function stateReminder(input, root) {
  const top = repoRoot(cwdOf(input));
  if (!top) return null;
  const stateTime = Math.max(...[join(root, ".agents", "STATE.md"), ...taskFiles(root)].map(mtimeOf));
  const newest = Math.max(0, ...changedFiles(top).filter((f) => !f.startsWith(".agents/")).map((f) => mtimeOf(join(top, f))));
  const marker = markerPath(input, root);
  const seen = readMarker(marker);
  const start = seen.start ?? 0; // 0 when the session's start wasn't recorded
  if (newest <= Math.max(stateTime, start)) return null; // nothing changed since the session started or the last update
  if (stateTime >= start && newest - stateTime < STALE_MS) return null; // updated this session, recently enough
  if (seen.reminded === stateTime) return null; // already reminded about this version
  writeMarker(marker, { ...seen, reminded: stateTime });
  return REMINDER;
}

/** The client-format output for a session event, or "" for nothing. */
export function contextHook(input) {
  const event = String(input.hook_event_name ?? "");
  const claude = event === "SessionStart" || event === "Stop";
  const root = stateRoot(cwdOf(input));
  if (root) {
    try {
      updateProjects(root);
    } catch {
      // PROJECTS.md is a convenience; never let it stop the session hook
    }
  }
  if (event === "SessionStart" || event === "sessionStart") {
    if (!root) return claude ? "" : "{}";
    const marker = markerPath(input, root);
    if (!readMarker(marker).start) writeMarker(marker, { start: Date.now() });
    const text = stateSummary(root, input.source);
    return claude
      ? JSON.stringify({ hookSpecificOutput: { hookEventName: "SessionStart", additionalContext: text } })
      : JSON.stringify({ additional_context: text });
  }
  const again = input.stop_hook_active === true || Number(input.loop_count ?? 0) > 0;
  const finished = input.status === undefined || input.status === "completed";
  const reminder = root && finished && !again ? stateReminder(input, root) : null;
  if (claude) return reminder ? JSON.stringify({ decision: "block", reason: reminder }) : "";
  return JSON.stringify(reminder ? { followup_message: reminder } : {});
}

/** Appends "date, skill, project, client" to ~/.agents/memory/skill-usage.tsv when a skill loads. */
export function logSkillUse(input) {
  const memory = join(agentsHome(), "memory");
  if (!existsSync(memory)) return;
  const event = String(input.hook_event_name ?? "");
  const tool = String(input.tool_name ?? "");
  const args = input.tool_input && typeof input.tool_input === "object" ? input.tool_input : {};
  let skill = null;
  if (event === "PreToolUse" && tool === "Skill") skill = args.skill ?? args.command ?? args.name;
  const reading = (event === "PreToolUse" && tool === "Read") || event === "beforeReadFile" || (event === "preToolUse" && /read/i.test(tool));
  if (!skill && reading) {
    const path = [input.file_path, ...Object.values(args)].find((v) => typeof v === "string" && basename(v) === "SKILL.md");
    if (path) skill = basename(dirname(path));
  }
  if (typeof skill !== "string" || !skill) return;
  const cwd = cwdOf(input);
  const project = basename(repoRoot(cwd) ?? cwd);
  const client = event === "PreToolUse" ? "claude-code" : "cursor";
  appendFileSync(join(memory, "skill-usage.tsv"), `${day(Date.now())}\t${skill}\t${project}\t${client}\n`);
}
