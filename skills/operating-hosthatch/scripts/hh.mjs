#!/usr/bin/env node
// HostHatch console client. The key stays in the environment and is never printed.
import { randomUUID } from "node:crypto";
import { billingMutation } from "./compute-gate.mjs";

const BASE = "https://console.hosthatch.com/api/v1";
const KEY_NAME = "CAMPBELL_HOSTHATCH_API_KEY";

function fail(message, code = 1) {
  process.stderr.write(`${message}\n`);
  process.exit(code);
}

function resolveUrl(input) {
  if (input.startsWith(`${BASE}/`) || input === BASE) return input;
  if (!input.startsWith("/") || input.startsWith("//") || input.includes("..")) {
    fail("Pass a path that starts with /, or a full console.hosthatch.com /api/v1 URL.");
  }
  return BASE + input;
}

function redact(text, key) {
  let out = String(text);
  if (key) out = out.split(key).join("[redacted]");
  return out.replace(/"(?:password|root_password)"\s*:\s*"[^"]*"/g, (match) => match.replace(/:\s*"[^"]*"/, ': "[redacted]"'));
}

function parseArgs(argv) {
  const args = [...argv];
  const approved = args[0] === "--compute-approved";
  if (approved) args.shift();
  const [method, target, body] = args;
  if (!method || !target) fail("Usage: hh.mjs [--compute-approved] <get|post|put|patch|delete|poll> <path> [json]");
  return { approved, method: method.toLowerCase(), target, body };
}

async function call(method, target, body, key) {
  const headers = { Authorization: `Bearer ${key}`, Accept: "application/json" };
  const init = { method, headers, redirect: "manual" };
  if (body !== undefined) {
    headers["Content-Type"] = "application/json";
    init.body = body;
  }
  const path = new URL(target).pathname;
  if (method === "POST" && (/\/actions\//.test(path) || billingMutation(method, target))) {
    headers["Idempotency-Key"] = randomUUID();
  }
  const response = await fetch(target, init);
  const text = await response.text();
  const retry = response.headers.get("retry-after");
  process.stdout.write(`${response.status}${retry ? ` retry-after=${retry}` : ""}\n${redact(text, key)}\n`);
  return response.status;
}

async function poll(target, key) {
  let wait = 3;
  for (let i = 0; i < 40; i += 1) {
    const headers = { Authorization: `Bearer ${key}`, Accept: "application/json" };
    const response = await fetch(target, { headers, redirect: "manual" });
    const text = await response.text();
    let status = "";
    try {
      status = JSON.parse(text).status || "";
    } catch {
      status = "";
    }
    if (response.status === 429 || response.status === 503) {
      const retry = Number(response.headers.get("retry-after") || 60);
      process.stdout.write(`${response.status} retry-after=${retry}\n`);
      await new Promise((resolve) => setTimeout(resolve, retry * 1000));
      continue;
    }
    if (status === "success" || status === "error" || (response.status >= 400 && status !== "running" && status !== "unknown")) {
      process.stdout.write(`${response.status}\n${redact(text, key)}\n`);
      return response.ok && status !== "error" ? 0 : 1;
    }
    await new Promise((resolve) => setTimeout(resolve, wait * 1000));
    wait = Math.min(wait + 2, 30);
  }
  fail("Action still running. Poll the action URL again later.");
}

const { approved, method, target, body } = parseArgs(process.argv.slice(2));
const key = process.env[KEY_NAME];
if (!key) fail(`Set ${KEY_NAME} in the environment. Do not read .env and do not print the value.`);
const url = resolveUrl(target);
const httpMethod = method === "poll" ? "GET" : method.toUpperCase();
if (!["GET", "POST", "PUT", "PATCH", "DELETE"].includes(httpMethod)) fail("Unknown method.");
if (billingMutation(httpMethod, url) && !approved) {
  fail("Blocked: this call can charge the account or change the plan. Ask the user for modify-compute-password first, then rerun with --compute-approved.", 2);
}

if (method === "poll") process.exit(await poll(url, key));
const status = await call(httpMethod, url, body, key);
process.exit(status >= 200 && status < 300 ? 0 : 1);
