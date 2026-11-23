// Tests for git-guard.mjs and install-git-hooks.sh. Run: node --test scripts/*.test.mjs
import assert from "node:assert/strict";
import { execFileSync, spawnSync } from "node:child_process";
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";

const GUARD = fileURLToPath(new URL("./git-guard.mjs", import.meta.url));
const INSTALL = fileURLToPath(new URL("./install-git-hooks.sh", import.meta.url));
const config = JSON.parse(readFileSync(new URL("./config.json", import.meta.url), "utf8"));
const AGENT = { name: config.identity.name, email: config.identity.email };
const isolated = { ...process.env, GIT_CONFIG_GLOBAL: "/dev/null", GIT_CONFIG_NOSYSTEM: "1" };
const as = (who) => ({ ...isolated, GIT_AUTHOR_NAME: who.name, GIT_AUTHOR_EMAIL: who.email, GIT_COMMITTER_NAME: who.name, GIT_COMMITTER_EMAIL: who.email });
const PRIVATE = { name: "Person", email: "person@example.com" };

function makeRepo() {
  const dir = mkdtempSync(join(tmpdir(), "git-guard-"));
  execFileSync("git", ["init", "-q", "-b", "main", dir], { env: isolated });
  return dir;
}
const git = (dir, args, env = as(AGENT)) => execFileSync("git", args, { cwd: dir, env, encoding: "utf8" }).trim();
const guard = (dir, mode, env, input = "") => spawnSync(process.execPath, [GUARD, mode], { cwd: dir, env, input, encoding: "utf8" });

test("identity: only the agent email or a GitHub noreply address passes", () => {
  const dir = makeRepo();
  try {
    assert.equal(guard(dir, "identity", as(AGENT)).status, 0);
    assert.equal(guard(dir, "identity", as({ name: "A", email: "123+a@users.noreply.github.com" })).status, 0);
    const blocked = guard(dir, "identity", as(PRIVATE));
    assert.equal(blocked.status, 1);
    assert.doesNotMatch(blocked.stderr, /person@example\.com/, "the private address is never echoed");
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test("commit: staged secrets are blocked, marked false positives pass", () => {
  const dir = makeRepo();
  const fakeKey = ["AKIA", "ABCDEFGHIJKLMNOP"].join("");
  try {
    writeFileSync(join(dir, ".env"), "TOKEN=x\n");
    git(dir, ["add", ".env"]);
    assert.match(guard(dir, "commit", as(AGENT)).stderr, /\.env is a secret-bearing file/);
    git(dir, ["rm", "-q", "--cached", ".env"]);
    writeFileSync(join(dir, "config.js"), `const key = "${fakeKey}";\n`);
    git(dir, ["add", "config.js"]);
    assert.match(guard(dir, "commit", as(AGENT)).stderr, /aws-access-key/);
    writeFileSync(join(dir, "config.js"), `const key = "${fakeKey}"; // agent-policy: allow-secret\n`);
    git(dir, ["add", "config.js"]);
    assert.equal(guard(dir, "commit", as(AGENT)).status, 0);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test("push: protected branches can't be rewritten or deleted; feature branches can", () => {
  const dir = makeRepo();
  const ZERO = "0".repeat(40);
  try {
    writeFileSync(join(dir, "a.txt"), "1\n");
    git(dir, ["add", "a.txt"]);
    git(dir, ["commit", "-qm", "one"]);
    const first = git(dir, ["rev-parse", "HEAD"]);
    writeFileSync(join(dir, "a.txt"), "2\n");
    git(dir, ["commit", "-qam", "two"]);
    const second = git(dir, ["rev-parse", "HEAD"]);
    git(dir, ["update-ref", "refs/remotes/origin/main", second]); // pretend the remote has "two"
    const rewrite = guard(dir, "push", as(AGENT), `refs/heads/main ${first} refs/heads/main ${second}\n`);
    assert.match(rewrite.stderr, /not a fast-forward/);
    assert.equal(guard(dir, "push", as(AGENT), `refs/heads/main ${second} refs/heads/main ${first}\n`).status, 0, "fast-forward is fine");
    assert.equal(guard(dir, "push", as(AGENT), `refs/heads/feat ${first} refs/heads/feat ${second}\n`).status, 0, "feature branches may be rewritten");
    assert.match(guard(dir, "push", as(AGENT), `(delete) ${ZERO} refs/heads/main ${second}\n`).stderr, /deleting the protected branch/);
    git(dir, ["commit", "-q", "--allow-empty", "-m", "private"], as(PRIVATE));
    const own = git(dir, ["rev-parse", "HEAD"]);
    assert.match(guard(dir, "push", as(AGENT), `refs/heads/feat ${own} refs/heads/feat ${ZERO}\n`).stderr, /non-agent email/);
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test("install-git-hooks.sh installs once and keeps a different existing hook", () => {
  const dir = makeRepo();
  try {
    const hooks = join(dir, ".git", "hooks");
    writeFileSync(join(hooks, "pre-push"), "#!/bin/sh\nexit 0\n");
    const install = () => spawnSync("sh", [INSTALL], { cwd: dir, env: isolated, encoding: "utf8" });
    const first = install();
    assert.equal(first.status, 1, "a kept hook is reported");
    assert.match(first.stderr, /kept your existing .*pre-push/);
    assert.match(readFileSync(join(hooks, "pre-commit"), "utf8"), /git-guard\.mjs" commit$/m);
    assert.match(readFileSync(join(hooks, "commit-msg"), "utf8"), /git-guard\.mjs" identity$/m);
    assert.equal(readFileSync(join(hooks, "pre-push"), "utf8"), "#!/bin/sh\nexit 0\n");
    assert.equal(install().stdout, "", "a second run installs nothing");
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test("install-git-hooks.sh --check adds a check that blocks commits when it fails", () => {
  const dir = makeRepo();
  try {
    const install = (...args) => spawnSync("sh", [INSTALL, ...args], { cwd: dir, env: isolated, encoding: "utf8" });
    install(); // the plain hooks first, as a repo set up earlier would have them
    writeFileSync(join(dir, "check.sh"), "test ! -e broken\n");
    assert.match(install("--check", "sh check.sh").stdout, /installed .*pre-commit/, "its own plain hook is upgraded");
    assert.match(readFileSync(join(dir, ".git", "hooks", "pre-commit"), "utf8"), /\|\| exit 1\nexec sh check\.sh$/m);
    writeFileSync(join(dir, "a.txt"), "a\n");
    git(dir, ["add", "a.txt", "check.sh"]);
    assert.equal(spawnSync("git", ["commit", "-qm", "ok"], { cwd: dir, env: as(AGENT) }).status, 0, "a passing check lets the commit through");
    writeFileSync(join(dir, "broken"), "");
    writeFileSync(join(dir, "b.txt"), "b\n");
    git(dir, ["add", "b.txt"]);
    assert.notEqual(spawnSync("git", ["commit", "-qm", "no"], { cwd: dir, env: as(AGENT) }).status, 0, "a failing check blocks it");
  } finally {
    rmSync(dir, { recursive: true, force: true });
  }
});

test("committing-safely shows the identity that config.json enforces", () => {
  const skill = readFileSync(new URL("../../committing-safely/SKILL.md", import.meta.url), "utf8");
  for (const role of ["GIT_AUTHOR", "GIT_COMMITTER"]) {
    assert.ok(skill.includes(`${role}_NAME='${AGENT.name}'`), role);
    assert.ok(skill.includes(`${role}_EMAIL='${AGENT.email}'`), role);
  }
});
