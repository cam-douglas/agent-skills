// Decides whether a shell command would spend money or change a HostHatch plan.
// Cursor asks. Grok cannot ask, so it allows the command only when --compute-approved is present.

const URL_RE = /https?:\/\/(?:console|cloud)\.hosthatch\.com[^\s'"]+/gi;
const PATH_RE = /(?:^|\s)(\/(?:projects|invoices|api)\/[^\s'"]+)/g;

export function billingMutation(method, rawUrl) {
  const m = String(method || "GET").toUpperCase();
  if (m === "GET" || m === "HEAD") return false;
  const path = String(rawUrl).split("?")[0].replace(/\/+$/, "");
  if (/\/upgrade-options$/.test(path) || /\/ip-change-options$/.test(path)) return false;
  if (/\/(?:upgrade|bandwidth|ip-change|cancel)$/.test(path)) return true;
  if (/\/invoices\/[^/]+\/pay$/.test(path)) return true;
  if (/\/api\/v1\/deploy$/.test(path)) return true;
  if (m === "POST" && /\/servers$/.test(path)) return true;
  return false;
}

function methodOf(command) {
  const flag = command.match(/(?:-X|--request)\s*[:=]?\s*(GET|POST|PUT|PATCH|DELETE|HEAD)\b/i);
  if (flag) return flag[1].toUpperCase();
  const hh = command.match(/\bhh\.mjs\s+(?:--compute-approved\s+)?(get|post|put|patch|delete|poll)\b/i);
  if (hh) return hh[1].toLowerCase() === "poll" ? "GET" : hh[1].toUpperCase();
  if (/\b(?:--json|-d|--data(?:-raw|-binary)?)\b/.test(command)) return "POST";
  const call = command.match(/\.(post|put|patch|delete)\s*\(/i);
  if (call) return call[1].toUpperCase();
  return "GET";
}

function targets(command) {
  const found = [];
  for (const match of command.matchAll(URL_RE)) found.push(match[0]);
  if (/\bhh\.mjs\b/.test(command)) {
    for (const match of command.matchAll(PATH_RE)) found.push(match[1]);
  }
  return found;
}

const MESSAGE = "This HostHatch call can charge the account or change the plan (including a smaller plan). Ask for modify-compute-password in chat, do not read it from .env, and do not continue until the user types it for this exact change.";

export function decide(command, client = "cursor") {
  const text = String(command || "");
  const method = methodOf(text);
  const hit = targets(text).some((url) => billingMutation(method, url));
  if (!hit) return { decision: "allow" };
  if (client === "grok" && /--compute-approved\b/.test(text)) return { decision: "allow" };
  return { decision: "ask", user: MESSAGE, agent: MESSAGE };
}
