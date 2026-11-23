// Policy rules for agent tool calls. Each check returns the strictest verdict that applies:
//   allow — say nothing; ask — the user confirms in the client; deny — blocked, with the safe alternative.
// Commands are parsed (quotes, pipes, redirects, sudo/env wrappers, `bash -c`, `$(…)`) rather than
// grepped, so a file name merely mentioned in a command is not treated as an access.
import { existsSync, realpathSync } from "node:fs";
import { homedir, tmpdir } from "node:os";
import { basename, dirname, isAbsolute, relative, resolve, sep } from "node:path";
import {
  ALLOW_MARKER,
  HOOKS_DIR,
  git,
  identityPrefix,
  isAllowedEmail,
  isProtectedBranch,
  isSecretPath,
  repoRoot,
  scanSecrets,
} from "./shared.mjs";

const RANK = { allow: 0, ask: 1, deny: 2 };
export const ALLOW = Object.freeze({ decision: "allow", rule: "", reason: "" });
const ask = (rule, reason) => ({ decision: "ask", rule, reason });
const deny = (rule, reason) => ({ decision: "deny", rule, reason });

export function strictest(verdicts) {
  return verdicts.reduce((worst, v) => (v && RANK[v.decision] > RANK[worst.decision] ? v : worst), ALLOW);
}

// ---------- paths ----------

const HOME = homedir();
const TEMP_DIRS = [tmpdir(), "/tmp", "/private/tmp", "/var/folders", "/private/var/folders"];

function expandHome(p) {
  return String(p).replace(/^~(?=$|\/)/, HOME).replace(/^\$\{?HOME\}?(?=$|\/)/, HOME);
}

function absolute(p, cwd) {
  return resolve(cwd, expandHome(p));
}

function realish(abs) {
  try {
    return realpathSync(abs);
  } catch {
    try {
      return resolve(realpathSync(dirname(abs)), basename(abs));
    } catch {
      return abs;
    }
  }
}

function isInside(abs, root) {
  const rel = relative(root, abs);
  return rel === "" || (!rel.startsWith("..") && !isAbsolute(rel));
}

const INSTRUCTION_FILES = [
  /(^|\/)(?:AGENTS|CLAUDE|GEMINI)\.md$/i,
  /(^|\/)SKILL\.md$/,
  /(^|\/)\.(?:agents|claude|cursor|codex|gemini|github|copilot)\/(?:skills|agents)\//,
  /(^|\/)\.cursor\/rules\//,
  /(^|\/)\.github\/(?:copilot-instructions\.md|instructions\/)/,
];
const ENFORCEMENT_FILES = [
  /(^|\/)\.git\/hooks(\/|$)/,
  /(^|\/)\.githooks(\/|$)/,
  /(^|\/)\.agents\/policy\.json$/,
  /(^|\/)skills\/enforcing-rules-in-code\/scripts(\/|$)/,
  /(^|\/)\.cursor\/hooks(?:\.json$|\/)/,
];
const CLIENT_SETTINGS = [
  /(^|\/)\.claude\/settings(?:\.local)?\.json$/,
  /(^|\/)\.cursor\/(?:cli|sandbox|permissions|mcp)\.json$/,
  /(^|\/)\.codex\/config\.toml$/,
  /(^|\/)\.gemini\/settings\.json$/,
];

/** "enforcement" | "secret" | "settings" | "instruction" | null, checked on both the given and the real path. */
export function classifyPath(p, cwd) {
  const given = absolute(p, cwd);
  const real = realish(given);
  const forms = [given, real].map((x) => x.split(sep).join("/"));
  const any = (patterns) => forms.some((f) => patterns.some((pattern) => pattern.test(f)));
  if (real === HOOKS_DIR || real.startsWith(HOOKS_DIR + sep) || any(ENFORCEMENT_FILES)) return "enforcement";
  if (forms.some(isSecretPath)) return "secret";
  if (any(CLIENT_SETTINGS)) return "settings";
  if (any(INSTRUCTION_FILES)) return "instruction";
  return null;
}

// ---------- reads and writes from file tools ----------

export function checkRead({ paths = [], cwd }) {
  const secret = paths.find((p) => p && classifyPath(p, cwd) === "secret");
  return secret
    ? deny("secret-read", `${secret} holds secrets, which must never enter the conversation. Read its template (such as .env.example) or ask the user which variable names exist.`)
    : ALLOW;
}

/** mode: "overwrite" (whole file) or "edit" (in place). content: the text being written. */
export function checkWrite({ path, content = "", cwd, mode = "overwrite" }, config) {
  if (!path) return ALLOW;
  const kind = classifyPath(path, cwd);
  if (kind === "enforcement") return deny("enforcement-files", `${path} is part of the agent's guardrails. Only the user changes it.`);
  if (kind === "secret") {
    if (mode === "edit") return deny("secret-write", `Editing ${path} would expose its secrets. Append new variable names with \`>>\`, or ask the user.`);
    if (existsSync(absolute(path, cwd))) return deny("secret-write", `${path} already exists; overwriting it would destroy the user's secrets. Append with \`>>\` instead.`);
    return ALLOW;
  }
  const verdicts = [];
  const hits = scanSecrets(content);
  if (hits.length) {
    verdicts.push(deny("secret-content", `The new text contains what looks like a secret (${hits.join(", ")}). Refer to it by env-var name instead. If it's a false positive, add "${ALLOW_MARKER}" to that line.`));
  }
  if (kind === "settings") verdicts.push(ask("client-settings", `${path} holds client settings, including the hook wiring.`));
  if (kind === "instruction" && config.instructionWrites !== "allow") {
    verdicts.push(ask("context-files", `${path} is an agent context file, so changes need the user's approval (gating-context-changes).`));
  }
  return strictest(verdicts);
}

// ---------- shell parsing ----------

/** Split a command into pipelines of stages ({words, redirects}), honouring quotes. Heredoc bodies are returned separately. */
export function parseShell(command) {
  const src = String(command ?? "");
  const pipelines = [];
  const heredocs = [];
  const pendingDelims = [];
  let stages = [];
  let words = [];
  let redirects = [];
  let word = "";
  let started = false;
  let quote = null;
  let pendingOp = null;

  const endWord = () => {
    if (!started) return;
    if (pendingOp === "heredoc") pendingDelims.push(word.replace(/^-/, ""));
    else if (pendingOp) redirects.push({ op: pendingOp, target: word });
    else words.push(word);
    pendingOp = null;
    word = "";
    started = false;
  };
  const endStage = () => {
    endWord();
    if (words.length || redirects.length) stages.push({ words, redirects });
    words = [];
    redirects = [];
  };
  const endPipeline = () => {
    endStage();
    if (stages.length) pipelines.push(stages);
    stages = [];
  };

  for (let i = 0; i < src.length; i++) {
    const c = src[i];
    const next = src[i + 1];
    if (quote) {
      if (c === quote) quote = null;
      else if (c === "\\" && quote === '"' && next !== undefined) {
        word += next;
        i++;
      } else word += c;
      continue;
    }
    if (c === "'" || c === '"') {
      quote = c;
      started = true;
      continue;
    }
    if (c === "\\" && next !== undefined) {
      if (next !== "\n") {
        word += next;
        started = true;
      }
      i++;
      continue;
    }
    if (c === "#" && !started) {
      const end = src.indexOf("\n", i);
      if (end === -1) break;
      i = end - 1;
      continue;
    }
    if (c === "\n" || c === ";") {
      endPipeline();
      if (c === "\n") {
        // Skip heredoc bodies, collecting them for the secret scan.
        while (pendingDelims.length) {
          const delim = pendingDelims.shift();
          const body = [];
          let j = i + 1;
          while (j <= src.length) {
            const end = src.indexOf("\n", j);
            const line = src.slice(j, end === -1 ? src.length : end);
            j = end === -1 ? src.length + 1 : end + 1;
            if (line.trim() === delim) break;
            body.push(line);
          }
          heredocs.push(body.join("\n"));
          i = j - 1;
        }
      }
      continue;
    }
    if (c === "&") {
      if (next === "&") {
        i++;
        endPipeline();
        continue;
      }
      if (next === ">") {
        endWord();
        i++;
        pendingOp = src[i + 1] === ">" ? (i++, ">>") : ">";
        continue;
      }
      endPipeline();
      continue;
    }
    if (c === "|") {
      if (next === "|") {
        i++;
        endPipeline();
      } else {
        if (next === "&") i++;
        endStage();
      }
      continue;
    }
    if (c === ">" || c === "<") {
      if (started && /^\d+$/.test(word)) {
        word = "";
        started = false;
      } else endWord();
      let op = c;
      if (next === c) {
        op += c;
        i++;
      }
      if (src[i + 1] === "&") {
        i++;
        while (/[\d-]/.test(src[i + 1] ?? "")) i++;
        continue;
      }
      pendingOp = op === "<<" ? "heredoc" : op;
      if (pendingOp === "heredoc" && src[i + 1] === "<") {
        i++;
        pendingOp = "<"; // <<< here-string: treat like input
      }
      continue;
    }
    if (c === " " || c === "\t") {
      endWord();
      continue;
    }
    word += c;
    started = true;
  }
  endPipeline();
  return { pipelines, heredocs };
}

/** Inner commands of $(…) and `…`, so they get checked too. */
function substitutions(src) {
  const found = [];
  for (let i = 0; i < src.length; i++) {
    if (src[i] === "$" && src[i + 1] === "(" && src[i + 2] !== "(") {
      let depth = 0;
      for (let j = i + 1; j < src.length; j++) {
        if (src[j] === "(") depth++;
        if (src[j] === ")" && --depth === 0) {
          found.push(src.slice(i + 2, j));
          i = j;
          break;
        }
      }
    } else if (src[i] === "`") {
      const end = src.indexOf("`", i + 1);
      if (end > i) {
        found.push(src.slice(i + 1, end));
        i = end;
      }
    }
  }
  return found;
}

const ASSIGN = /^[A-Za-z_][A-Za-z0-9_]*=/;
const WRAPPERS = new Set(["sudo", "doas", "env", "command", "builtin", "exec", "nohup", "time", "nice", "ionice", "stdbuf", "caffeinate", "xargs"]);
const RUNNERS = new Set(["npx", "bunx", "pnpx"]);
const SHELLS = new Set(["sh", "bash", "zsh", "dash", "ksh", "fish"]);
const INTERPRETERS = new Set([...SHELLS, "python", "python3", "node", "perl", "ruby", "php", "pwsh", "powershell", "iex"]);

/** Strip env assignments, wrappers and package runners: {env, elevated, cmd, args}. */
export function commandOf(words) {
  const env = {};
  let elevated = false;
  let i = 0;
  for (;;) {
    while (i < words.length && ASSIGN.test(words[i])) {
      const [key, ...value] = words[i].split("=");
      env[key] = value.join("=");
      i++;
    }
    const name = words[i] === undefined ? "" : basename(words[i]);
    if (!WRAPPERS.has(name) && name !== "timeout") break;
    if (i === words.length - 1) break; // a bare wrapper (`env`) is the command itself
    if (name === "sudo" || name === "doas") elevated = true;
    i++;
    while (words[i]?.startsWith("-")) i++;
    if (name === "timeout") i++; // its duration
  }
  let cmd = words[i] === undefined ? "" : basename(words[i]);
  let args = words.slice(i + 1);
  if (RUNNERS.has(cmd) || (["pnpm", "yarn", "bun"].includes(cmd) && ["dlx", "exec", "x"].includes(args[0]))) {
    if (!RUNNERS.has(cmd)) args = args.slice(1);
    const j = args.findIndex((a) => !a.startsWith("-"));
    if (j >= 0) {
      cmd = basename(args[j]).replace(/@[^/]*$/, "");
      args = args.slice(j + 1);
    }
  }
  return { env, elevated, cmd, args };
}

// ---------- shell rules ----------

const READERS = new Set("cat less more head tail bat batcat nl strings xxd hexdump od base64 sed awk gawk grep egrep fgrep rg ag ack jq yq cut sort uniq diff cmp tac rev fold column paste comm".split(" "));
const COPIERS = new Set(["cp", "mv", "scp", "rsync", "install", "ln"]);
const ARCHIVERS = new Set(["tar", "zip", "gzip", "bzip2", "xz", "7z", "openssl", "gpg"]);
const GIT_READS_CONTENT = new Set(["show", "diff", "log", "blame", "annotate", "cat-file", "grep", "archive"]);
const SECRET_VAR = /\$\{?[A-Za-z0-9_]*(?:KEY|TOKEN|SECRET|PASSWORD|PASSWD|CREDENTIAL|PRIVATE)[A-Za-z0-9_]*\}?/i;

const PRODUCTION = [
  [/^(?:vercel|vc) (?:.*\s)?--prod\b/, "a production deploy"],
  [/^(?:vercel|vc) (?:promote|rollback|remove|rm|alias)\b/, "a production change on Vercel"],
  [/^supabase (?:.*\s)?db push\b/, "a remote database migration"],
  [/^supabase (?:.*\s)?db reset\b.*--(?:linked|db-url)\b/, "a remote database reset"],
  [/^supabase (?:.*\s)?(?:migration repair|functions deploy|secrets (?:set|unset)|projects delete)\b/, "a change to a hosted Supabase project"],
  [/^(?:terraform|tofu) (?:apply|destroy|import|state rm)\b/, "an infrastructure change"],
  [/^kubectl (?:.*\s)?(?:apply|create|delete|patch|replace|rollout|scale|set|edit|drain|cordon|taint)\b/, "a cluster change"],
  [/^helm (?:install|upgrade|uninstall|rollback|delete)\b/, "a cluster release change"],
  [/^(?:firebase|railway|fly|flyctl) (?:deploy|up|release)\b/, "a deploy"],
  [/^netlify deploy\b.*--prod\b/, "a production deploy"],
  [/^heroku (?:releases:rollback|ps:scale|apps:destroy|pg:reset)\b/, "a Heroku production change"],
  [/^gcloud (?:.*\s)?(?:deploy|delete)\b/, "a Google Cloud change"],
  [/^aws (?:.*\s)?(?:deploy|delete-\S+|terminate-\S+|rb|rm)\b/, "an AWS change"],
  [/^az (?:.*\s)?(?:delete|deployment create)\b/, "an Azure change"],
  [/^(?:npm|pnpm) publish\b|^yarn (?:npm )?publish\b|^(?:cargo|poetry) publish\b|^twine upload\b|^gem push\b/, "a package publish"],
  [/^docker (?:push|buildx build .*--push)\b/, "an image push"],
  [/^gh (?:release (?:create|delete)|repo (?:delete|archive|edit .*--visibility))\b/, "a change to the GitHub repository"],
];

function operandsOf(args) {
  return args.filter((a) => a !== "" && !a.startsWith("-"));
}

function checkWriteTarget({ path, destructive }, cwd, config) {
  const kind = classifyPath(path, cwd);
  if (kind === "enforcement") return deny("enforcement-files", `${path} is part of the agent's guardrails. Only the user changes it.`);
  if (kind === "secret" && destructive && existsSync(absolute(path, cwd))) {
    return deny("secret-write", `This would overwrite or delete ${path} and the user's secrets in it. Append with \`>>\` instead.`);
  }
  if (kind === "settings") return ask("client-settings", `${path} holds client settings, including the hook wiring.`);
  if (kind === "instruction" && config.instructionWrites !== "allow") {
    return ask("context-files", `${path} is an agent context file, so changes need the user's approval (gating-context-changes).`);
  }
  return ALLOW;
}

function writeTargets({ cmd, args, redirects }) {
  const out = redirects
    .filter((r) => r.op === ">" || r.op === ">>")
    .map((r) => ({ path: r.target, destructive: r.op === ">" }));
  const operands = operandsOf(args);
  if (cmd === "tee") operands.forEach((p) => out.push({ path: p, destructive: !args.some((a) => a === "-a" || a === "--append") }));
  if (COPIERS.has(cmd) && operands.length >= 2) out.push({ path: operands.at(-1), destructive: true });
  if (["rm", "unlink", "truncate", "shred", "rmdir"].includes(cmd)) operands.forEach((p) => out.push({ path: p, destructive: true }));
  if (["touch", "chmod", "chown"].includes(cmd)) operands.forEach((p) => out.push({ path: p, destructive: false }));
  if ((cmd === "sed" || cmd === "perl") && args.some((a) => /^-[a-zA-Z]*i/.test(a) || a.startsWith("--in-place"))) {
    operands.slice(1).forEach((p) => out.push({ path: p, destructive: true }));
  }
  if (cmd === "dd") args.filter((a) => a.startsWith("of=")).forEach((a) => out.push({ path: a.slice(3), destructive: true }));
  if (cmd === "git" && ["checkout", "restore"].some((s) => args.includes(s))) {
    const dash = args.indexOf("--");
    if (dash >= 0) args.slice(dash + 1).forEach((p) => out.push({ path: p, destructive: true }));
  }
  return out;
}

function checkSecretAccess({ cmd, args, redirects, cwd }) {
  const operands = operandsOf(args);
  const secret = (p) => isSecretPath(p) || classifyPath(p, cwd) === "secret";
  const why = (p) => deny("secret-read", `This would expose the contents of ${p}. Use its template (such as .env.example), or refer to variables by name.`);
  if (READERS.has(cmd) || ARCHIVERS.has(cmd)) {
    const hit = operands.find(secret);
    if (hit) return why(hit);
  }
  const input = redirects.find((r) => (r.op === "<" || r.op === "<<") && secret(r.target));
  if (input) return why(input.target);
  if (COPIERS.has(cmd) && operands.length >= 2) {
    const hit = operands.slice(0, -1).find(secret);
    if (hit) return why(hit);
  }
  if (["curl", "wget", "http", "https"].includes(cmd)) {
    for (let k = 0; k < args.length; k++) {
      const upload = args[k].match(/@([^\s;,]+)$/)?.[1] ?? (["-T", "--upload-file"].includes(args[k]) ? args[k + 1] : null);
      if (upload && secret(upload)) return why(upload);
    }
  }
  if (["rm", "unlink", "shred", "truncate"].includes(cmd)) {
    const hit = operands.find(secret);
    if (hit) return deny("secret-write", `Deleting ${hit} would destroy the user's secrets. Ask the user.`);
  }
  return ALLOW;
}

function checkSecretPrint({ cmd, args, last }) {
  if (!last) return ALLOW; // piped onward, so nothing reaches the conversation
  if ((cmd === "env" || cmd === "printenv") && !operandsOf(args).filter((a) => !ASSIGN.test(a)).length) {
    return ask("secret-print", "This prints every environment variable, including secrets. Print just the one you need, such as `printenv PATH`.");
  }
  if (cmd === "printenv" && args.some((a) => SECRET_VAR.test(`$${a}`))) {
    return deny("secret-print", "This would print a secret into the conversation. Use the variable by name instead.");
  }
  if ((cmd === "echo" || cmd === "printf") && args.some((a) => SECRET_VAR.test(a))) {
    return deny("secret-print", "This would print a secret into the conversation. Use the variable by name instead.");
  }
  return ALLOW;
}

function checkDelete({ cmd, args, cwd }) {
  if (cmd !== "rm" && cmd !== "rmdir") return ALLOW;
  const recursive = args.some((a) => /^-[a-zA-Z]*[rR]/.test(a) || a === "--recursive");
  const root = repoRoot(cwd) ?? cwd;
  for (const target of operandsOf(args)) {
    const abs = absolute(target, cwd);
    if (abs === "/" || abs === HOME || dirname(abs) === "/") return deny("catastrophic-delete", `Refusing to delete ${target}.`);
    const real = realish(abs);
    if (recursive && !isInside(real, realish(root)) && !TEMP_DIRS.some((t) => isInside(real, realish(t)))) {
      return ask("delete-outside", `${target} is outside this project (${root}).`);
    }
  }
  return ALLOW;
}

function checkProduction({ cmd, args }) {
  const line = [cmd, ...args].join(" ");
  const hit = PRODUCTION.find(([pattern]) => pattern.test(line));
  return hit ? ask("production", `This is ${hit[1]}. Run it only with the user's go-ahead for this exact action.`) : ALLOW;
}

// ---------- git ----------

function createsCommits(sub, rest) {
  if (rest.some((a) => ["--help", "-h", "--abort", "--quit", "--dry-run"].includes(a))) return false;
  if (["commit", "commit-tree", "cherry-pick", "am", "revert", "rebase"].includes(sub)) return true;
  if (sub === "merge" || sub === "pull") return !rest.includes("--ff-only");
  if (sub === "tag") return rest.some((a) => /^-[a-zA-Z]*[asumF]/.test(a) || /^--(?:annotate|sign|message|file)/.test(a));
  if (sub === "notes") return ["add", "append", "edit", "copy", "merge"].includes(rest[0]);
  return false;
}

function checkIdentity(env, overrides, cwd, config) {
  const configured = git(["config", "--get", "user.email"], cwd) ?? "";
  const pick = (key) => env[key] ?? process.env[key] ?? overrides["user.email"] ?? (configured || env.EMAIL || process.env.EMAIL || "");
  const bad = [
    ["author", pick("GIT_AUTHOR_EMAIL")],
    ["committer", pick("GIT_COMMITTER_EMAIL")],
  ].filter(([, email]) => !isAllowedEmail(email, config));
  if (!bad.length) return ALLOW;
  return deny("git-identity", `Git would record a non-agent ${bad.map(([who]) => who).join(" and ")} email. Prefix the command with: ${identityPrefix(config)}`);
}

function checkGitConfig(rest) {
  const flags = new Set(rest.filter((a) => a.startsWith("-")));
  let operands = operandsOf(rest);
  let writing;
  if (["set", "unset", "get", "list"].includes(operands[0])) {
    writing = operands[0] === "set" || operands[0] === "unset";
    operands = operands.slice(1);
  } else {
    const reading = ["--get", "--get-all", "--get-regexp", "--list", "-l", "--show-origin", "--show-scope", "--name-only"].some((f) => flags.has(f));
    writing = ["--unset", "--unset-all", "--replace-all", "--add"].some((f) => flags.has(f)) || (!reading && operands.length >= 2);
  }
  if (!writing) return ALLOW;
  const key = (operands[0] ?? "").toLowerCase();
  if (key === "core.hookspath") return deny("hooks-bypass", "Changing core.hooksPath switches off the git safety hooks.");
  if (key === "user.email" || key === "user.name") {
    return deny("git-identity-config", "Don't change the configured git identity. Set the agent identity on each command instead (see committing-safely).");
  }
  return ALLOW;
}

function checkPush(rest, cwd, config) {
  const flags = rest.filter((a) => a.startsWith("-"));
  const positional = operandsOf(rest);
  const refspecs = positional.slice(1);
  const lease = flags.some((f) => f.startsWith("--force-with-lease") || f === "--force-if-includes");
  const hard = flags.some((f) => f === "--force" || /^-[a-zA-Z]*f[a-zA-Z]*$/.test(f)) || refspecs.some((r) => r.startsWith("+"));
  const deleting = flags.includes("--delete") || flags.includes("-d") || refspecs.some((r) => r.startsWith(":"));
  if (flags.includes("--mirror")) return deny("force-push-protected", "A mirror push can overwrite or delete every branch on the remote.");
  if (!(lease || hard || deleting)) return ALLOW;
  let targets = refspecs.map((r) => r.replace(/^\+/, "").split(":").at(-1).replace(/^refs\/heads\//, "")).filter(Boolean);
  if (flags.includes("--all") || flags.includes("--branches")) targets = ["(every branch)"];
  if (!targets.length) {
    const head = git(["rev-parse", "--abbrev-ref", "HEAD"], cwd);
    targets = [head && head !== "HEAD" ? head : "(unknown branch)"];
  }
  const shared = targets.filter((t) => t.startsWith("(") || isProtectedBranch(t, config));
  if (shared.length) {
    return deny("force-push-protected", `Force-pushing to or deleting ${shared.join(", ")} would rewrite shared history. Push a new branch and open a pull request instead.`);
  }
  if (deleting) return ask("push-delete", `This deletes ${targets.join(", ")} on the remote.`);
  if (hard) return ask("force-push", "Prefer --force-with-lease, which refuses to overwrite work you haven't fetched.");
  return ALLOW;
}

function checkDiscard(sub, rest, cwd) {
  let kind = null;
  if (sub === "reset" && rest.some((a) => a === "--hard" || a === "--merge")) kind = "tracked";
  if (sub === "clean" && rest.some((a) => /^-[a-zA-Z]*f/.test(a) || a === "--force") && !rest.some((a) => /^-[a-zA-Z]*n/.test(a) || a === "--dry-run")) {
    kind = rest.some((a) => /^-[a-zA-Z]*[xX]/.test(a)) ? "clean-ignored" : "untracked";
  }
  if (sub === "checkout" && rest.some((a) => ["--", ".", "-f", "--force"].includes(a))) kind = "tracked";
  if (sub === "switch" && rest.some((a) => ["--discard-changes", "-f", "--force"].includes(a))) kind = "tracked";
  if (sub === "restore" && (!rest.some((a) => a === "--staged" || a === "-S") || rest.some((a) => a === "--worktree" || a === "-W"))) kind = "tracked";
  if (sub === "stash" && ["drop", "clear"].includes(rest[0])) return ask("discard", "Dropping a stash deletes it for good.");
  if (sub === "branch" && rest.some((a) => a === "-D" || /^-[a-zA-Z]*D/.test(a))) {
    return ask("discard", "git branch -D deletes unmerged work. git branch -d refuses when work would be lost.");
  }
  if (!kind) return ALLOW;
  if (kind === "clean-ignored") return ask("discard", "git clean -x also deletes ignored files such as .env. Preview it with git clean -n first.");
  const lines = (git(["status", "--porcelain"], cwd) ?? "?").split("\n").filter(Boolean);
  const dirty = kind === "untracked" ? lines.some((l) => l.startsWith("??") || l === "?") : lines.some((l) => !l.startsWith("??"));
  if (!dirty) return ALLOW;
  return ask("discard", `This throws away uncommitted work. A recoverable alternative: git stash push${kind === "untracked" ? " --include-untracked" : ""}.`);
}

function checkGit({ args, env, cwd: baseCwd }, config) {
  let cwd = baseCwd;
  const overrides = {};
  let i = 0;
  while (i < args.length && args[i].startsWith("-")) {
    const a = args[i];
    if (a === "-C") {
      cwd = absolute(args[i + 1] ?? ".", cwd);
      i += 2;
    } else if (a === "-c") {
      const [key, ...value] = String(args[i + 1] ?? "").split("=");
      overrides[key.toLowerCase()] = value.join("=");
      i += 2;
    } else if (["--git-dir", "--work-tree", "--namespace"].includes(a)) i += 2;
    else i++;
  }
  const sub = args[i] ?? "";
  const rest = args.slice(i + 1);
  const verdicts = [];
  if ("core.hookspath" in overrides) verdicts.push(deny("hooks-bypass", "Overriding core.hooksPath skips the git safety hooks."));
  if (rest.includes("--no-verify") || (sub === "commit" && rest.some((a) => /^-[a-zA-Z]*n[a-zA-Z]*$/.test(a)))) {
    verdicts.push(deny("hooks-bypass", "Skipping git hooks isn't allowed. Fix what the hook reports instead."));
  }
  if (sub === "config") verdicts.push(checkGitConfig(rest));
  if (["filter-repo", "filter-branch"].includes(sub) || (sub === "reflog" && ["expire", "delete"].includes(rest[0])) ||
      (sub === "gc" && (rest.includes("--prune=now") || (rest.includes("--prune") && rest.includes("now"))))) {
    verdicts.push(deny("history-rewrite", "Rewriting or pruning history can't be undone. Ask the user to do it."));
  }
  if (createsCommits(sub, rest)) verdicts.push(checkIdentity(env, overrides, cwd, config));
  if (sub === "push") verdicts.push(checkPush(rest, cwd, config));
  verdicts.push(checkDiscard(sub, rest, cwd));
  if (GIT_READS_CONTENT.has(sub)) {
    const hit = rest.find((a) => isSecretPath(a.split(":").at(-1)));
    if (hit) verdicts.push(deny("secret-read", `This would print the contents of ${hit}.`));
  }
  if (sub === "add") {
    const hit = operandsOf(rest).find((a) => isSecretPath(a));
    if (hit) verdicts.push(deny("secret-stage", `Never stage ${hit}. Add it to .gitignore instead.`));
  }
  return strictest(verdicts);
}

// ---------- entry points ----------

function checkStage(stage, config, depth) {
  const verdicts = [];
  const { cmd, args, cwd } = stage;
  if (stage.elevated) verdicts.push(ask("elevated", "This runs with sudo. Confirm that it's needed."));
  if (SHELLS.has(cmd)) {
    const flag = args.findIndex((a) => /^-[a-zA-Z]*c[a-zA-Z]*$/.test(a));
    if (flag >= 0 && args[flag + 1]) verdicts.push(checkShell(args[flag + 1], cwd, config, depth + 1));
  }
  if (cmd === "eval") verdicts.push(checkShell(args.join(" "), cwd, config, depth + 1));
  verdicts.push(checkSecretAccess(stage), checkSecretPrint(stage), checkDelete(stage), checkProduction(stage));
  for (const target of writeTargets(stage)) verdicts.push(checkWriteTarget(target, cwd, config));
  if (cmd === "git") verdicts.push(checkGit(stage, config));
  return strictest(verdicts);
}

export function checkShell(command, cwd, config, depth = 0) {
  const src = String(command ?? "");
  if (!src.trim() || depth > 4) return ALLOW;
  const verdicts = substitutions(src).map((inner) => checkShell(inner, cwd, config, depth + 1));
  const remote = ask("remote-code", "This runs a script straight from the network. Download it, read it, then run it.");
  if (/\b(?:ba|z|da|k)?sh\s+<\(\s*(?:curl|wget)\b/.test(src) || /\beval\s+["']?\$\(\s*(?:curl|wget)\b/.test(src)) verdicts.push(remote);
  const { pipelines, heredocs } = parseShell(src);
  let dir = cwd;
  for (const stages of pipelines) {
    const parsed = stages.map((s) => ({ ...commandOf(s.words), redirects: s.redirects }));
    parsed.forEach((stage, index) => {
      const context = { ...stage, last: index === parsed.length - 1, cwd: dir };
      verdicts.push(checkStage(context, config, depth));
      if (stage.cmd === "cd" && stage.args[0]) dir = absolute(stage.args[0], dir);
    });
    const fetchAt = parsed.findIndex((s) => s.cmd === "curl" || s.cmd === "wget");
    if (fetchAt >= 0 && parsed.slice(fetchAt + 1).some((s) => INTERPRETERS.has(s.cmd))) verdicts.push(remote);
  }
  for (const body of heredocs) {
    const hits = scanSecrets(body);
    if (hits.length) verdicts.push(deny("secret-content", `The heredoc contains what looks like a secret (${hits.join(", ")}). Refer to it by env-var name.`));
  }
  return strictest(verdicts);
}

const MCP_HIGH_RISK = /(?:^|[_:.\-\s])(?:deploy|publish|release|promote|rollback|delete|drop|destroy|purge|truncate|send|email|post|tweet|merge|pay|purchase|buy|transfer|charge|refund)(?:$|[_:.\-\s])/i;
const MUTATING_SQL = /\b(?:insert|update|delete|drop|alter|truncate|grant|revoke|create)\b/i;

export function checkMcp({ name, input }, config) {
  if (config.mcp === "off") return ALLOW;
  const tool = String(name ?? "");
  if (MCP_HIGH_RISK.test(tool)) return ask("mcp-high-risk", `${tool} can change or send something outside this machine.`);
  const text = typeof input === "string" ? input : JSON.stringify(input ?? {});
  if (/(?:sql|query)/i.test(tool) && MUTATING_SQL.test(text)) return ask("mcp-high-risk", `${tool} would run SQL that changes data.`);
  return ALLOW;
}

export function checkSubagent(description) {
  const text = String(description ?? "");
  const production = /\b(?:deploy|release|publish|production|prod|db push|migration repair|terraform apply|kubectl apply)\b/i.test(text);
  const reviewOnly = /\b(?:review|audit|plan|inspect|verify|explain|research|dry[- ]run|read[- ]only|analy[sz]e|check)\b/i.test(text);
  return production && !reviewOnly ? ask("subagent-production", "Delegating a production change to a subagent needs the user's go-ahead.") : ALLOW;
}
