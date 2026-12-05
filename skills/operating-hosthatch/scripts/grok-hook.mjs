#!/usr/bin/env node
// Grok PreToolUse adapter. Grok has no ask, so a billed call without --compute-approved is denied.
import { readFileSync } from "node:fs";
import { decide } from "./compute-gate.mjs";

let input = {};
try {
  input = JSON.parse(readFileSync(0, "utf8") || "{}");
} catch {
  process.stdout.write(`${JSON.stringify({ decision: "deny", reason: "HostHatch gate could not read the hook event." })}\n`);
  process.exit(2);
}
const command = input.command || input.toolInput?.command || input.tool_input?.command || "";
const verdict = decide(String(command), "grok");
if (verdict.decision === "allow") process.exit(0);
const reason = `${verdict.agent} Grok cannot show an approval card, so this is blocked until the command includes --compute-approved after the user types the password.`;
process.stdout.write(`${JSON.stringify({ decision: "deny", reason })}\n`);
process.stderr.write(`${reason}\n`);
process.exit(2);
