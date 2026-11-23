#!/usr/bin/env node
// Agent hook entry point: reads one event as JSON on stdin and answers in the client's own format.
//   Claude Code: PreToolUse, SessionStart and Stop hooks in settings.json. Cursor: the events in hooks.json.
// The rules live in rules.mjs and the session hooks in context.mjs; ../references/policy-hook.md lists both.
import { readFileSync } from "node:fs";
import { pathToFileURL } from "node:url";
import { CONTEXT_EVENTS, contextHook, logSkillUse } from "./context.mjs";
import { ALLOW, checkMcp, checkRead, checkShell, checkSubagent, checkWrite, strictest } from "./rules.mjs";
import { loadConfig } from "./shared.mjs";

const CLAUDE_WRITE_TOOLS = /^(?:Write|Edit|MultiEdit|NotebookEdit)$/;
const CURSOR_WRITE_TOOLS = /(?:^|[:\s])(?:write|edit|delete|applypatch|move|rename|createfile)(?:$|[:\s])/i;
const PATH_KEY = /(?:^|_)(?:path|file|filename|target|destination|notebook)$/i;

function pathsIn(value, out = []) {
  if (Array.isArray(value)) value.forEach((v) => pathsIn(v, out));
  else if (value && typeof value === "object") {
    for (const [key, child] of Object.entries(value)) {
      if (typeof child === "string" && PATH_KEY.test(key)) out.push(child);
      else if (typeof child === "object") pathsIn(child, out);
    }
  }
  return out;
}

function writtenText(tool, args) {
  if (tool === "Write") return args.content ?? "";
  if (tool === "Edit") return args.new_string ?? "";
  if (tool === "MultiEdit") return (args.edits ?? []).map((e) => e.new_string ?? "").join("\n");
  if (tool === "NotebookEdit") return args.new_source ?? "";
  return JSON.stringify(args);
}

/** The verdict for one hook event: {decision: allow|ask|deny, rule, reason}. */
export function decide(input) {
  const cwd = input.cwd || process.cwd();
  const config = loadConfig(cwd);
  const event = String(input.hook_event_name ?? "");
  const tool = String(input.tool_name ?? "");
  const args = input.tool_input && typeof input.tool_input === "object" ? input.tool_input : {};

  if (event === "PreToolUse") {
    if (tool === "Bash") return checkShell(args.command ?? "", cwd, config);
    if (tool === "Read" || tool === "Grep") return checkRead({ paths: [args.file_path ?? args.path].filter(Boolean), cwd });
    if (CLAUDE_WRITE_TOOLS.test(tool)) {
      const path = args.file_path ?? args.notebook_path ?? "";
      return checkWrite({ path, content: writtenText(tool, args), cwd, mode: tool === "Write" ? "overwrite" : "edit" }, config);
    }
    if (tool.startsWith("mcp__")) return checkMcp({ name: tool, input: args }, config);
    if (tool === "Task" || tool === "Agent") return checkSubagent(args.description);
    return ALLOW;
  }
  if (event === "beforeShellExecution") return checkShell(String(input.command ?? ""), cwd, config);
  if (event === "beforeReadFile") return checkRead({ paths: [input.file_path ?? input.path].filter(Boolean), cwd });
  if (event === "beforeMCPExecution") return checkMcp({ name: tool, input: input.tool_input }, config);
  if (event === "subagentStart") return checkSubagent(input.task ?? input.description);
  if (event === "preToolUse") {
    const paths = pathsIn(args);
    if (CURSOR_WRITE_TOOLS.test(tool)) {
      return strictest(paths.map((path) => checkWrite({ path, content: writtenText(tool, args), cwd, mode: "edit" }, config)));
    }
    return checkRead({ paths, cwd });
  }
  return ALLOW;
}

function respond(input, verdict) {
  const message = `[${verdict.rule}] ${verdict.reason}`;
  if (input?.hook_event_name === "PreToolUse") {
    // Claude Code: say nothing on allow, so its own permission prompts still apply.
    if (verdict.decision === "allow") return "";
    return JSON.stringify({
      hookSpecificOutput: { hookEventName: "PreToolUse", permissionDecision: verdict.decision, permissionDecisionReason: message },
    });
  }
  const out = { permission: verdict.decision };
  if (verdict.decision !== "allow") Object.assign(out, { user_message: message, agent_message: message });
  return JSON.stringify(out);
}

function main() {
  let input = null;
  try {
    input = JSON.parse(readFileSync(0, "utf8"));
  } catch {
    // fall through: an unreadable event is put to the user rather than allowed silently
  }
  if (CONTEXT_EVENTS.has(input?.hook_event_name)) {
    let context = "";
    try {
      context = contextHook(input);
    } catch {
      // session events only add context, so a failure here must never block the session
    }
    if (context) process.stdout.write(`${context}\n`);
    return;
  }
  let verdict;
  try {
    verdict = input ? decide(input) : { decision: "ask", rule: "policy-input", reason: "The policy hook couldn't read this event." };
  } catch (error) {
    verdict = { decision: "ask", rule: "policy-error", reason: `The policy hook failed (${error.message}). Confirm this action yourself.` };
  }
  const output = respond(input, verdict);
  if (output) process.stdout.write(`${output}\n`);
  if (verdict.decision === "allow") {
    try {
      logSkillUse(input);
    } catch {
      // the usage log is best effort
    }
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) main();
