---
name: enforcing-rules-in-code
description: Moves rules that must always hold out of prose into hooks, permission rules or CI, and ships the pack's own policy, session and git hooks. Use when a written rule keeps being broken, a mistake would be costly or irreversible (secrets, git identity, force pushes, production), a hook blocked something, or a hook needs adding or testing. Not for preferences or one-off corrections.
---

# Enforcing rules in code

Rules written in prose weaken as the context grows, and agents can miss or misread them. Hooks, permissions and scripts use no context tokens and hold every time. Enforce the rule in code, and explain it in one line.

## Which rules belong in code

A rule belongs in code when both of these are true:
- It can be checked from the action itself: the command, the path or the tool call.
- Breaking it is costly, irreversible, or a security or privacy problem.

Examples: a wrong git identity, committing secrets, reading `.env` files, force-pushing a protected branch, production deploys, remote database changes, and edits to the enforcement itself.

Keep style, judgement and anything that depends on intent as prose.

## Mechanisms, most local first

| Mechanism | What it stops | Notes |
|---|---|---|
| Agent hook (before a tool runs) | The agent's tool call | **Claude Code:** a `PreToolUse` hook in `settings.json`. To deny, print `{"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": "…"}}`, or exit 2 with the reason on stderr. To have the user confirm first, use `"ask"`. To allow, print nothing, so the normal permission prompts still apply. A hook that crashes lets the call through.<br>**Cursor:** events in `hooks.json` (`preToolUse`, `beforeShellExecution`, `beforeReadFile`, `beforeMCPExecution`, `subagentStart`), with `failClosed: true` where it's supported.<br>Formats differ between clients, so check the current docs |
| Permission rules | Tool calls that match a pattern | Each client's allow and deny lists, such as `Read(.env*)`. Simpler than a hook, but they can't express logic |
| Git hooks | Commits and pushes, whether from an agent, another tool or a person | `pre-commit`, `commit-msg` and `pre-push`, in the repo's effective hooks directory (`git rev-parse --git-path hooks`). They fail closed. They aren't versioned, so install them from a script |
| CI checks and branch protection | Merges | The only control that runs off your machine. Required for real protection |
| Provider controls | Deploys and data | Scoped tokens, with credentials kept in CI or with the provider |

Hooks are guardrails, not a security boundary: anyone with write access, agent or human, can edit them. Protect the hook files and their wiring with the hook itself. Rely on branch protection and scoped credentials for real security.

## Procedure

1. **State the rule as a test of the action.** For example: "deny any shell command that matches X, unless Y".
2. **Pick the most local mechanism that sees the action** (see the table). Use two layers for anything critical, such as an agent hook plus a git hook.
3. **Pick the decision.** Deny what's never right, and name the safe alternative in the message. Ask for what's legitimate with the user's go-ahead, such as deploys and publishing. Allow everything else silently, so the hook isn't disruptive.
4. **Write the check as a small pure function,** with a thin adapter for each client that turns its input format into a decision and then into its output format.
   - Parse the command (quotes, pipes, redirects, and wrappers such as `sudo` and `bash -c`) rather than searching its text, so a file that's only mentioned isn't treated as accessed.
   - Make messages specific: say what was blocked and what to do instead.
   - Never print the secret that triggered a block. Give the path and the rule ID.
5. **Test it:**
   - allowed and denied cases, including near misses (allow `git restore --staged`, deny `git restore`)
   - one end-to-end run of the hook with real stdin for each client's format
6. **Protect it.** Add the hook file, its wiring config and the git hooks to the hook's own protected paths.
7. **Shrink the prose.** Replace the prose rule with one line in the always-on file: the rule, then "a hook denial is final: stop and report it".
8. **Propose the change** through `gating-context-changes`, because wiring a hook changes live configuration.

## This pack's hooks

The pack ships a complete implementation of this procedure in `scripts/`:
- `policy.mjs` is the agent hook, for Claude Code and Cursor.
- `rules.mjs` holds the rules.
- `context.mjs` holds the session hooks. They show STATE.md's summary at session start and after compaction, remind the agent when STATE.md falls behind, and keep `PROJECTS.md` and the skill-usage log.
- `shared.mjs` holds the secret patterns, the identity check and the config loading.
- `git-guard.mjs` and `install-git-hooks.sh` are the git hooks. `--check "<command>"` adds a repo's own checks to pre-commit.
- `config.json` holds the identity, the protected branches and the modes.

The installer wires them in with `assets/claude-code.json` and `assets/cursor-hooks.json`.

When a hook blocks or questions an action, a session hook needs explaining, or a project needs different settings, read [references/policy-hook.md](references/policy-hook.md). It lists every rule, the safe alternatives and the config. Test the hooks with `node --test scripts/*.test.mjs`.

## Checks

- The tests pass for every client format.
- The prose version of the rule is one line, and it appears in one place.

## Never

- Weaken or bypass a hook to finish a task, for example with `--no-verify` or by editing the hook.
- Treat a hook as a security boundary.
- Repeat the rule's details in prose. The code is their home.
