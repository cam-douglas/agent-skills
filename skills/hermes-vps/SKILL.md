---
name: hermes-vps
description: >-
  Reference and routine for working with Cam's HostHatch VPS and the "Hermes"
  agent orchestration system running on it -- SSH access, checking on Hermes,
  the Cursor/Claude/OpenCode A2A coding backends wired to it, the coding-task
  routing logic, the handover mailbox, and safe procedure for editing
  production scripts there. Use this whenever the user mentions Hermes, the
  VPS, the HostHatch box, droplet-campbell, A2A, cursor-a2a/claude-a2a/
  opencode-a2a, or asks to check on / configure / debug / extend the agent
  setup on that machine -- even if they just say "check the VPS" or "is
  Hermes okay" without naming any of the above explicitly.
---

# Hermes VPS

Cam's HostHatch VPS runs "Hermes," a custom multi-agent orchestrator, plus
three coding-agent backends wired to it over A2A (Cursor, Claude, OpenCode).
This skill is the map so you don't have to re-derive the architecture from
scratch every time -- read the relevant section, then act. Provider billing,
firewalls, snapshots and other console API calls are `operating-hosthatch`.

## Access

SSH aliases live in `~/.ssh/config` on Cam's Mac:

| Alias | User | Use for |
|---|---|---|
| `hermes-droplet-campbell` (= `hermes-vps`) | `hermes` | All normal Hermes/agent work. Default choice. |
| `droplet-campbell` | `root` | Admin-only work (systemd units outside hermes's `--user` scope, package installs, etc.) |
| `droplet-campbell-do` / `hermes-droplet-campbell-do` | — | Old DigitalOcean box, rollback only. **Do not use for real work.** |

```bash
ssh hermes-droplet-campbell "some command"
```

**Login-shell gotcha:** interactive/login SSH sessions on this box source
`~/.profile`, **not** `~/.bashrc`. Several CLI installers (opencode's, at
least) append their `PATH` line to `.bashrc` only, which silently does
nothing for a normal `ssh host` session. If a command "isn't found" or "the
command doesn't open" right after installing something, check whether its
PATH line landed in `.bashrc` and copy it into `~/.profile` too. Verify with
`ssh host 'bash -lc "which <cmd>"'` (a true login shell), not a bare
non-login `ssh host "which <cmd>"`.

## What Hermes is

A custom agent orchestrator running as the `hermes` user, code at
`/home/hermes/.hermes/hermes-agent`. Main gateway process (`hermes-serve`)
exposes an API on `127.0.0.1:8642` and a generic A2A endpoint on `9900`.
Hermes is the **top-level orchestrator** across Cam's projects -- by design
it does not do granular coding itself; it hands coding work out to whichever
backend is appropriate and expects a status report back.

"Hermes Desktop" is just the UI rendering Hermes's own sessions/chats -- to
make something show up there, post a chat message into a Hermes session (see
"Sending a message to Hermes" below). There's no separate push/notification
API.

## Quick health check

The first thing to do whenever asked to check on Hermes or the VPS:

```bash
ssh hermes-droplet-campbell "systemctl --user status cursor-a2a claude-a2a opencode-a2a --no-pager
/home/hermes/.hermes/hermes-agent/venv/bin/python /home/hermes/.hermes/scripts/hermes_budget_router.py status
tmux ls 2>&1"
```

`hermes_budget_router.py status` reports current spend, whether Hermes is
over its hourly budget, and the standing `coding_to_cursor` policy.
`tmux ls` shows any in-flight Claude/OpenCode jobs (see below).

## The three coding backends (A2A peers)

Each is a Python `http.server` peer plus a `systemd --user` service, spawning
work per-task and reporting back to Hermes when done. All three follow the
same shape: agent card at `/.well-known/agent-card.json`, `SendMessage`
accepts a task and returns "accepted" immediately (not "done"), a background
thread waits for the real work to finish and then calls
`a2a_call.py hermes` with the result.

| Backend | Port | systemd unit | Script | Execution |
|---|---|---|---|---|
| Cursor | 9901 | `cursor-a2a.service` | `cursor_a2a_server.py` | Plain background process (`cursor-agent -p --trust`), the default/paid backend |
| Claude | 9902 | `claude-a2a.service` | `claude_a2a_server.py` | Own `tmux` session, `claude -p --dangerously-skip-permissions --model claude-sonnet-5 --effort medium` |
| OpenCode | 9903 | `opencode-a2a.service` | `opencode_a2a_server.py` | Own `tmux` session, free OpenRouter models only |

Job artifacts: `/home/hermes/.hermes/runtime/<backend>-a2a-jobs/<job_id>.*`
(`.json` metadata, `.log` output; Claude/OpenCode also get `.sh` wrapper and
`.done` sentinel since tmux can't be `Popen.wait()`-ed directly). Watch a
live job: `tmux attach -t <backend>-a2a-<job_id>` (detach with `Ctrl-b d`,
don't kill it).

**Claude auth**: `~/.claude/.credentials.json` on the VPS is a Team
subscription OAuth token (not an API key -- keeps it off PAYG billing).
`~/.claude/settings.json` has `"permissions": {"defaultMode":
"bypassPermissions"}` set as the persistent default, so this applies even
outside the A2A wrapper's explicit flag.

**OpenCode**: restricted in code to the `:free`-suffixed OpenRouter models
from Hermes's own `fallback_providers` list in `/home/hermes/.hermes/
config.yaml` -- it hard-filters to `:free` regardless of what config.yaml
contains, so it can never reach a paid model even by accident. It tries each
free model in order (an actual bash `for` loop -- see gotcha below) and, if
none can resolve the task, escalates **directly to Cursor** (not routed back
through Hermes first), while separately telling Hermes it escalated so
nobody mistakes that for a new coding request or a silent success.

### Sending a test message / a message to Hermes

```bash
ssh hermes-droplet-campbell "/home/hermes/.hermes/hermes-agent/venv/bin/python \
  /home/hermes/.hermes/scripts/a2a_call.py <cursor|claude|opencode|hermes> \
  'message text' --title 'Some title'"
```

Calling the `hermes` peer this way is how you surface something on Hermes
Desktop: it does `POST /api/sessions` + `POST /api/sessions/{id}/chat`
against the `api_server` key in `config.yaml`, creating or reusing a named
session that shows up in the Desktop sidebar.

## Coding-task routing logic

Lives in `/home/hermes/.hermes/scripts/hermes_budget_router.py`, injected
into every Hermes turn via the hook `/home/hermes/.hermes/hooks/
cursor-router-hook.py`. Key functions:

- `cursor_available()` -- `systemctl --user is-active cursor-a2a.service`
  AND scans the 3 most recent `cursor-a2a-jobs/*.log` files (30-min window)
  for account-level failure text (`ActionRequiredError`, "usage limit",
  "Cannot use this model"). This is how a Cursor plan usage-cap outage gets
  detected automatically, without anyone having to notice and flip a switch.
- `opencode_suitable()` -- binary installed AND `OPENROUTER_API_KEY=`
  present in `/home/hermes/.hermes/.env`.
- `default_coding_backend()` -- cursor if available, else opencode if
  suitable, else claude. This is the availability-only fallback; whether a
  *specific* easy task should go to OpenCode even though Cursor is up is
  left to Hermes's own judgment via injected policy text, not hardcoded --
  that's a semantic call a regex can't make well.

Standing toggles: `/home/hermes/.hermes/runtime/cursor_routing.json`
(`coding_to_cursor`, `claude_fallback_enabled`, `opencode_fallback_enabled`,
`hourly_limit_usd`). Flip coding routing with:

```bash
ssh hermes-droplet-campbell "/home/hermes/.hermes/hermes-agent/venv/bin/python \
  /home/hermes/.hermes/scripts/hermes_budget_router.py coding [on|off]"
```

## Handover mailbox

A durable JSON-file mailbox alongside A2A, at `/home/hermes/.hermes/
handover/{inbox,archive}/<id>.json`, script `cursor_hermes_handover.py`
(CLI alias `cursor-hermes-handover`). Valid agents: `cursor`, `hermes`,
`claude`, `opencode`, `both` (as a `--to`).

```bash
cursor-hermes-handover inbox --for hermes          # what's open, addressed to hermes
cursor-hermes-handover leave --from hermes --to cursor \
  --title T --summary S --task "do the thing" --kind task --priority normal
cursor-hermes-handover ack --by hermes <id>
cursor-hermes-handover done --by hermes <id>
cursor-hermes-handover consume --by hermes --all-open   # bulk-archive noise/status packets
cursor-hermes-handover show <id>
```

Before touching any inbox packet, check what it is and who created it --
some are auto-generated Hermes follow-ups (e.g. "verify what that last job
did") that are safe to close once you know the answer, but packets that
predate your current session and aren't yours to explain should be left
alone.

## Safe procedure for editing production scripts

Everything under `/home/hermes/.hermes/scripts/` runs live and is watched by
systemd services and Hermes's own hooks. Every time you change one:

1. **Back it up first**, to a fresh timestamped folder:
   ```bash
   ssh hermes-droplet-campbell "TS=\$(date -u +%Y%m%dT%H%M%SZ); \
     mkdir -p /home/hermes/.hermes-rollback/\$TS && \
     cp /home/hermes/.hermes/scripts/<file>.py /home/hermes/.hermes-rollback/\$TS/"
   ```
2. **Deploy** the new version (`scp`), then compile-check with the venv's
   own interpreter before trusting it:
   ```bash
   ssh hermes-droplet-campbell "/home/hermes/.hermes/hermes-agent/venv/bin/python \
     -m py_compile /home/hermes/.hermes/scripts/<file>.py && echo OK"
   ```
3. **Restart** only the systemd service that actually depends on the
   changed file (`systemctl --user restart <name>.service`) -- the router
   hook itself is invoked fresh per Hermes turn, so it needs no restart.
4. **Test the real path**, not just the unit -- e.g. after touching routing
   logic, run the actual hook with a synthetic payload:
   ```bash
   echo '{"hook_event_name":"user_message","user_message":"...","session_id":"test-session","is_first_turn":true}' \
     | ssh hermes-droplet-campbell /home/hermes/.hermes/hooks/cursor-router-hook.py
   ```
   `session_id: "test-session"` is a recognized no-op sentinel that skips
   leaving real handover packets, so you can safely dry-run routing changes.

## Known gotchas worth remembering

- **tmux server vs. client environment**: `tmux new-session` is a request
  to a long-lived tmux *server* process, which forks the new pane using
  *its own* environment snapshot -- not necessarily the environment of
  whatever just called `tmux new-session`. A systemd `EnvironmentFile=`
  credential (e.g. `OPENROUTER_API_KEY`) is therefore **not** reliably
  inherited by a freshly spawned tmux pane. Any wrapper script that tmux
  runs and that needs such a credential must `source` the env file itself
  at the top (`set -a; source /home/hermes/.hermes/.env; set +a`) rather
  than trusting inheritance. This caused a real, silent, "works when I test
  it directly but fails identically across every model when spawned for
  real" bug -- worth checking first if a tmux-spawned job fails uniformly
  across otherwise-unrelated attempts.
- **`break` needs a real loop**: a bash `break` statement outside an actual
  `for`/`while`/`until` construct is a silent no-op -- it does not error,
  it just continues to the next line. If you want "try these N things,
  stop at the first success," build a real loop (e.g. over a bash array),
  don't unroll N copies of the same `if ...; then break; fi` block as flat
  top-level statements.
- **Login shell PATH**: see the Access section above -- `.profile`, not
  `.bashrc`, is what actually gets sourced here.

## Delegate-all profiles (job-apps and any future bot)

Named profiles on campbell (`~/.hermes/profiles/<name>/`) delegate **every** substantive user
message to the coding backend instead of working in Hermes. Implemented in
`hermes_budget_router.py` (`delegate_all`, default ON for any non-default profile, OFF for default):

- The `pre_llm_call` hook dispatches the request via `a2a_call.py <backend> ... --context <profile>::<session>`
  with a pointer to the profile's `SOUL.md` as binding instructions. Backend = cursor, else claude,
  else codex, else opencode (same availability chain as coding). Deduped per (session, message) in
  `profiles/<name>/runtime/delegated.json`.
- Result returns via the backend's FINAL STATUS callback: `a2a_call.py hermes --context <profile>::<ctx>`
  is routed into **that profile's own session** (`hermes -p <profile> chat --source a2a`, one session
  per context), never the default profile's. If the job died on a provider limit, the callback turn
  auto-redispatches to the next backend (`delegate_failover`).
- Backend job logs are always read from the shared home (`HERMES_SHARED_HOME`), so availability is
  correct inside any profile.
- Onboard a new profile: `scripts/onboard_profile_delegation.sh <profile>` (approves its hooks,
  turns delegate on, runs `hooks doctor`). **A profile's hooks do nothing until approved**: unapproved
  = no routing and no deny-dangerous safety hook, silently.
- Toggle: `HERMES_HOME=<profile home> python scripts/hermes_budget_router.py delegate [on|off]`.
- Backends have no browser/computer-use/messaging tools: steps needing them are listed under
  "Needs orchestrator:" in the backend's report and stay with the profile's Hermes.

### job-apps specifics (2026-10-02)

- Mode is **prepare-and-notify**: the bot never submits or logs in anywhere; it sends Cam a READY package
  (iMessage text + WhatsApp attachments via `hermes send`, files as `MEDIA:/path` lines). Rules live in
  `profiles/job-apps/SOUL.md` (SYSTEM.md + SOUL.md concatenated; `context_file_max_chars: 60000` set because
  Hermes truncates SOUL.md at 20000 by default).
- Discovery uses LinkedIn public pages read logged out (search URL with f_TPR + sortBy=DD works without login); no Indeed MCP installed.
- Shared headless Chrome = `chromium-cdp.service`; its limits are raised by the drop-in
  `~/.config/systemd/user/chromium-cdp.service.d/limits.conf` (the original TasksMax=64/MemoryMax=256M broke every page load).
- Google/LinkedIn refuse sign-in in that headless browser by design; do not try to spoof around it.

- campbell now runs the **multiplexed host gateway** (`gateway.multiplex_profiles: true`, pre-change config in `~/.hermes-rollback/config.yaml.pre-multiplex`): one gateway serves `default` and `job-apps`, and its cron ticker runs both profiles' jobs. job-apps has `platforms.email.enabled: false` and `platforms.a2a.enabled: false` so it can't double-poll Cam's inbox or rebind port 9900.
- job-apps schedule: `job-apps-daily-start` (0 12 * * *) and `job-apps-daily-stop` (1 18 * * *), Australia/Sydney, `hermes -p job-apps cron list`. iMessage only (no WhatsApp) for this workflow; files go as `MEDIA:/path` lines via `hermes send --to photon`.
- Canonical docs: `profiles/job-apps/tools/fetch_canonical.py` -> `workspace/source-cache/Canonical_{Resume,Cover}.docx` (OneDrive names Cam_Douglas_Resume.docx / Cam_Douglas_Cover.docx).
- job-apps cron jobs are **no-agent script jobs** (`scripts/daily-start.sh`, `daily-stop.sh` -> `scripts/cron_delegate.py`, prompts in `profiles/job-apps/prompts/`): they dispatch straight to the coding backend. Reason: shell hooks do NOT reliably fire for cron agent turns inside the shared multiplexed gateway, so an agent-type cron job would not delegate (verified: bot answered a cron prompt itself). Test with `cron_delegate.py daily-start --dry-run`.
- Editing a hook script trips the allowlist mtime check: `hermes hooks revoke "<command>"` then `hermes --accept-hooks [-p profile] chat -q ping -Q`, for each profile.
- Message format: exactly one iMessage per job (`Company - Role | fit | A$base | URL` + `MEDIA:` lines), end-of-run `DONE n ready, m skipped, k blocked`.
