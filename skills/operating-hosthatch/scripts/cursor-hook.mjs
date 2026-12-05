#!/usr/bin/env node
// Cursor beforeShellExecution adapter. Prints the permission JSON Cursor expects.
import { readFileSync } from "node:fs";
import { decide } from "./compute-gate.mjs";

let input = {};
try {
  input = JSON.parse(readFileSync(0, "utf8") || "{}");
} catch {
  input = {};
}
const command = input.command || input.tool_input?.command || input.toolInput?.command || "";
const verdict = decide(String(command), "cursor");
if (verdict.decision === "allow") {
  process.stdout.write(`${JSON.stringify({ permission: "allow" })}\n`);
} else {
  process.stdout.write(`${JSON.stringify({
    permission: "ask",
    user_message: verdict.user,
    agent_message: verdict.agent,
  })}\n`);
}
