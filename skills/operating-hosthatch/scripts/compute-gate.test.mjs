import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import test from "node:test";
import { decide } from "./compute-gate.mjs";

const ask = (command) => assert.equal(decide(command).decision, "ask", command);
const allow = (command) => assert.equal(decide(command).decision, "allow", command);

test("reads and ordinary changes are allowed", () => {
  allow("curl -fsS https://console.hosthatch.com/api/v1/me/");
  allow("curl https://console.hosthatch.com/api/v1/projects/acme/servers/774736/upgrade-options/");
  allow("node hh.mjs post /projects/acme/servers/774736/actions/create-snapshot/");
  allow("node hh.mjs post /projects/acme/firewall-groups/ '{\"name\":\"hh-ingress\"}'");
  allow("echo hosthatch docs");
});

test("plan and payment calls ask", () => {
  ask("curl -X POST https://console.hosthatch.com/api/v1/projects/acme/servers/774736/upgrade/ -d '{\"product_id\":1}'");
  ask("curl -X POST https://console.hosthatch.com/api/v1/projects/acme/servers/774736/bandwidth/");
  ask("curl -X POST https://console.hosthatch.com/api/v1/projects/acme/servers/774736/ip-change/");
  ask("curl -X POST https://console.hosthatch.com/api/v1/projects/acme/servers/ -d '{\"hostname\":\"x\"}'");
  ask("curl -X POST https://console.hosthatch.com/api/v1/invoices/9/pay/");
  ask("curl -X POST https://console.hosthatch.com/api/v1/projects/acme/servers/774736/cancel/");
  ask("curl -X POST https://cloud.hosthatch.com/api/v1/deploy");
  ask("node hh.mjs --compute-approved post /projects/acme/servers/774736/upgrade/ '{}'");
});

test("grok allows a billed hh.mjs call only with the flag", () => {
  const blocked = "node hh.mjs post /projects/acme/servers/774736/upgrade/ '{}'";
  const approved = "node hh.mjs --compute-approved post /projects/acme/servers/774736/upgrade/ '{}'";
  assert.equal(decide(blocked, "grok").decision, "ask");
  assert.equal(decide(approved, "grok").decision, "allow");
});

test("the client refuses a billed path before any network call", () => {
  const root = dirname(fileURLToPath(import.meta.url));
  const result = spawnSync(process.execPath, [join(root, "hh.mjs"), "post", "/projects/acme/servers/1/upgrade/", "{}"], {
    env: { ...process.env, CAMPBELL_HOSTHATCH_API_KEY: "not-a-real-key" },
    encoding: "utf8",
  });
  assert.equal(result.status, 2);
  assert.doesNotMatch(`${result.stdout}${result.stderr}`, /not-a-real-key/);
});
