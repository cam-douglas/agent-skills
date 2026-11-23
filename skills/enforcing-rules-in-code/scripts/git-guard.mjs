#!/usr/bin/env node
// Git hooks for every agent and person working in a repo:
//   pre-commit → `node git-guard.mjs commit`   (identity + staged secrets)
//   commit-msg → `node git-guard.mjs identity`
//   pre-push   → `node git-guard.mjs push`     (identity of pushed commits, no force/delete on protected branches)
// Install with install-git-hooks.sh. These checks see the real commit, however the command was typed.
import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";
import { pathToFileURL } from "node:url";
import { git, identityPrefix, isAllowedEmail, isProtectedBranch, isSecretPath, loadConfig, scanSecrets } from "./shared.mjs";

const MAX_SCAN_BYTES = 1_000_000;
const ZERO = /^0+$/;

function emailOf(ident) {
  return /<([^>]*)>/.exec(ident ?? "")?.[1] ?? "";
}

export function identityProblems(config, cwd) {
  return [
    ["author", emailOf(git(["var", "GIT_AUTHOR_IDENT"], cwd))],
    ["committer", emailOf(git(["var", "GIT_COMMITTER_IDENT"], cwd))],
  ]
    .filter(([, email]) => !isAllowedEmail(email, config))
    .map(([who]) => `the ${who} email is not the agent identity or a GitHub noreply address. Use: ${identityPrefix(config)} git …`);
}

export function stagedProblems(cwd) {
  const names = (git(["diff", "--cached", "--name-only", "-z", "--diff-filter=ACMR"], cwd) ?? "").split("\0").filter(Boolean);
  const problems = [];
  for (const name of names) {
    if (isSecretPath(name)) {
      problems.push(`${name} is a secret-bearing file; unstage it and add it to .gitignore`);
      continue;
    }
    try {
      const size = Number(git(["cat-file", "-s", `:${name}`], cwd));
      if (!size || size > MAX_SCAN_BYTES) continue;
      const bytes = execFileSync("git", ["cat-file", "-p", `:${name}`], { cwd });
      if (bytes.includes(0)) continue;
      const hits = scanSecrets(bytes.toString("utf8"), { generic: true });
      if (hits.length) problems.push(`${name} contains what looks like a secret (${hits.join(", ")})`);
    } catch {
      // A path that vanished from the index has nothing to scan.
    }
  }
  return problems;
}

export function pushProblems(updates, config, cwd) {
  const problems = [];
  for (const line of String(updates).trim().split("\n").filter(Boolean)) {
    const [, localSha, remoteRef, remoteSha] = line.trim().split(/\s+/);
    if (!localSha || !remoteRef) continue;
    const branch = remoteRef.replace(/^refs\/heads\//, "");
    const guarded = isProtectedBranch(branch, config);
    if (ZERO.test(localSha)) {
      if (guarded) problems.push(`deleting the protected branch ${branch} is not allowed`);
      continue;
    }
    if (guarded && !ZERO.test(remoteSha) && git(["merge-base", "--is-ancestor", remoteSha, localSha], cwd) === null) {
      problems.push(`${branch} is protected and this push would rewrite its history (not a fast-forward)`);
    }
    const range = ZERO.test(remoteSha) ? [localSha, "--not", "--remotes"] : [`${remoteSha}..${localSha}`];
    const emails = (git(["log", "--format=%ae%n%ce", ...range], cwd) ?? "").split("\n").filter(Boolean);
    if (emails.some((email) => !isAllowedEmail(email, config))) {
      problems.push(`commits pushed to ${branch} include a non-agent email; rewrite them with the agent identity before pushing`);
    }
  }
  return problems;
}

function main(mode) {
  const cwd = process.cwd();
  const config = loadConfig(cwd);
  let problems;
  if (mode === "identity") problems = identityProblems(config, cwd);
  else if (mode === "commit") problems = [...identityProblems(config, cwd), ...stagedProblems(cwd)];
  else if (mode === "push") problems = pushProblems(readFileSync(0, "utf8"), config, cwd);
  else {
    process.stderr.write("usage: git-guard.mjs identity | commit | push\n");
    process.exit(2);
  }
  if (problems.length) {
    process.stderr.write(problems.map((p) => `git-guard: ${p}\n`).join(""));
    process.exit(1);
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) main(process.argv[2]);
