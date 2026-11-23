// Helpers shared by the agent hook (rules.mjs, policy.mjs) and the git hooks (git-guard.mjs).
import { execFileSync } from "node:child_process";
import { existsSync, readFileSync, realpathSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

export const HOOKS_DIR = realpathSync(dirname(fileURLToPath(import.meta.url)));
export const ALLOW_MARKER = "agent-policy: allow-secret";

/** True when the module at `url` is the script node was started with. Compares real paths, because the
 * installer wires hooks through ~/.agents links and node resolves those before running the script. */
export function isMain(url) {
  try {
    return Boolean(process.argv[1]) && realpathSync(process.argv[1]) === realpathSync(fileURLToPath(url));
  } catch {
    return false;
  }
}

export function git(args, cwd) {
  try {
    return execFileSync("git", args, { cwd, encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] }).trim();
  } catch {
    return null;
  }
}

export function repoRoot(cwd) {
  return git(["rev-parse", "--show-toplevel"], cwd);
}

/** Defaults from config.json, overridden key by key by <repo>/.agents/policy.json. */
export function loadConfig(cwd = process.cwd()) {
  const config = JSON.parse(readFileSync(join(HOOKS_DIR, "config.json"), "utf8"));
  const root = repoRoot(cwd);
  const override = root && join(root, ".agents", "policy.json");
  if (override && existsSync(override)) {
    try {
      Object.assign(config, JSON.parse(readFileSync(override, "utf8")));
    } catch {
      // A malformed override is ignored, so it can't weaken the defaults by accident.
    }
  }
  return config;
}

const ENV_TEMPLATE = /^\.env\.(?:example|sample|template|defaults?|dist)$/i;

export function isSecretPath(value) {
  const path = String(value ?? "").replaceAll("\\", "/").replace(/^file:\/\//, "");
  const name = path.split("/").filter(Boolean).at(-1) ?? "";
  if (/^\.env(?:\.|$)/i.test(name)) return !ENV_TEMPLATE.test(name);
  return (
    /^\.envrc$/i.test(name) ||
    /\.(?:pem|key|p12|pfx|p8|keystore|jks|ppk)$/i.test(name) ||
    /^(?:credentials?|secrets?|auth)\.json$/i.test(name) ||
    /service[-_]?account.*\.json$/i.test(name) ||
    /^id_(?:rsa|ed25519|ecdsa|dsa)$/i.test(name) ||
    /^\.(?:netrc|npmrc|pypirc|pgpass)$/i.test(name) ||
    /(^|\/)\.aws\/credentials$/i.test(path) ||
    /(^|\/)\.config\/gcloud\/application_default_credentials\.json$/i.test(path) ||
    /(^|\/)\.docker\/config\.json$/i.test(path)
  );
}

// Split so this file never matches its own scanner.
const PEM_BEGIN = ["-----", "BEGIN"].join("");
const SECRET_RULES = [
  ["private-key", new RegExp(`${PEM_BEGIN}(?: [A-Z0-9]+)* PRIVATE KEY-----`)],
  ["aws-access-key", /\b(?:AKIA|ASIA)[0-9A-Z]{16}\b/],
  ["github-token", /\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36,}\b|\bgithub_pat_[A-Za-z0-9_]{50,}\b/],
  ["gitlab-token", /\bglpat-[A-Za-z0-9_-]{20,}\b/],
  ["slack-token", /\bxox[abprs]-[0-9A-Za-z-]{10,}\b/],
  ["stripe-live-key", /\b(?:sk|rk)_live_[0-9A-Za-z]{20,}\b/],
  ["google-api-key", /\bAIza[0-9A-Za-z_-]{35}\b/],
  ["openai-or-anthropic-key", /\bsk-(?:ant-|proj-|svcacct-)?[A-Za-z0-9_-]{32,}\b/],
  ["npm-token", /\bnpm_[A-Za-z0-9]{36}\b/],
];
const GENERIC_RULE = [
  "assignment-secret",
  /\b(?:api[_-]?key|access[_-]?token|auth[_-]?token|client[_-]?secret|private[_-]?key|password|passwd|secret)\b["']?\s*[:=]\s*["'][^"'\s]{12,}["']/i,
];

/** Rule IDs of secrets found in text. Lines containing ALLOW_MARKER are skipped. Never returns the values. */
export function scanSecrets(text, { generic = false } = {}) {
  const hits = new Set();
  for (const line of String(text ?? "").split("\n")) {
    if (line.includes(ALLOW_MARKER)) continue;
    for (const [id, pattern] of SECRET_RULES) if (pattern.test(line)) hits.add(id);
    if (generic && GENERIC_RULE[1].test(line)) hits.add(GENERIC_RULE[0]);
  }
  return [...hits];
}

export function isAllowedEmail(email, config) {
  const value = String(email ?? "").trim().replace(/^['"]|['"]$/g, "").toLowerCase();
  if (!value) return false;
  if (value === config.identity.email.toLowerCase()) return true;
  return (config.allowedEmailPatterns ?? []).some((pattern) => new RegExp(pattern).test(value));
}

export function identityPrefix(config) {
  const { name, email } = config.identity;
  return `GIT_AUTHOR_NAME='${name}' GIT_AUTHOR_EMAIL='${email}' GIT_COMMITTER_NAME='${name}' GIT_COMMITTER_EMAIL='${email}'`;
}

export function isProtectedBranch(branch, config) {
  const name = String(branch ?? "").replace(/^refs\/heads\//, "");
  return (config.protectedBranches ?? []).some((pattern) =>
    new RegExp(`^${pattern.replace(/[.+?^${}()|[\]\\]/g, "\\$&").replace(/\*/g, ".*")}$`).test(name),
  );
}
