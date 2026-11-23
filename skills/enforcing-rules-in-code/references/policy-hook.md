# The pack's policy hook and git hooks

Read this file when a hook blocked or questioned an action and you need the safe alternative, when a session hook needs explaining, when a project needs different settings, or when you're wiring a client. The code is in `scripts/` and runs on every tool call, session start, end of turn, commit and push. It's never loaded into context.

## Contents
- Files
- Decisions
- Rules
- Session hooks
- Git hooks
- Configuration
- Wiring
- Limits

## Files

| File | Role |
|---|---|
| `scripts/policy.mjs` | The agent hook. It reads one event on stdin and replies in the client's own format: Claude Code `PreToolUse`, `SessionStart` and `Stop`, or Cursor's `hooks.json` events |
| `scripts/context.mjs` | The session hooks: the STATE.md summary, the end-of-turn reminder, `PROJECTS.md` and the skill-usage log |
| `scripts/rules.mjs` | The rules. It parses each command, including quotes, pipes, redirects, `sudo`/`env` wrappers, `bash -c`, `$(…)` and heredocs, then decides allow, ask or deny |
| `scripts/shared.mjs` | Secret patterns, the identity check and config loading, shared with the git hooks |
| `scripts/git-guard.mjs` | The git hooks: commit identity, staged secrets, and pushes to protected branches |
| `scripts/install-git-hooks.sh` | Installs the git hooks in one repo. It never overwrites a hook that's already there, except its own plain pre-commit when adding `--check "<command>"`, which also runs that command before each commit |
| `scripts/config.json` | The agent's git identity, allowed emails, protected branches and modes. It's the only place the identity is defined |
| `assets/claude-code.json`, `assets/cursor-hooks.json` | Wiring templates. The pack installer merges them into each client's settings |

## Decisions

| Decision | Means | What you do |
|---|---|---|
| **deny** | The action is never right | Use the alternative named in the message |
| **ask** | Legitimate, but needs the user's go-ahead | The client asks the user to confirm before the action runs |
| **allow** | Nothing to flag | Nothing. The client's own permission prompts still apply |

When several rules match, the strictest decision wins. Rules look at what an action does, not at words that happen to appear in it. So `echo .env >> .gitignore`, `ls .env`, and `cp .env.example .env` when there's no `.env` yet are all allowed.

## Rules

| Rule | Decision | When it fires |
|---|---|---|
| `secret-read` | deny | A secret file (`.env*` except templates, keys, credential JSON, `.npmrc` and so on) would be read, printed, copied, archived or uploaded. This covers file tools, the shell, and `git show` or `git diff` |
| `secret-write` | deny | An existing secret file would be overwritten, edited or deleted. Appending with `>>` and creating a new file are fine |
| `secret-stage` | deny | `git add` is run on a secret file |
| `secret-content` | deny | Text written to a non-secret file contains a token or private key (AWS, GitHub, GitLab, Slack, Stripe live, Google, OpenAI/Anthropic, npm, PEM). Mark a false positive by adding `agent-policy: allow-secret` to that line |
| `secret-print` | deny / ask | Deny: `echo` or `printenv` of a variable with a secret-like name. Ask: a bare `env` or `printenv`. Piping a value onward is fine |
| `git-identity` | deny | A command that creates commits would record a non-agent email. The rule checks the email git would actually use: inline env vars, then `-c`, then git config |
| `git-identity-config` | deny | Changing `user.email` or `user.name` in git config |
| `hooks-bypass` | deny | `--no-verify`, `commit -n`, or overriding `core.hooksPath` |
| `history-rewrite` | deny | `filter-repo`, `filter-branch`, `reflog expire` or `reflog delete`, `gc --prune=now` |
| `force-push-protected` | deny | Force-pushing, pushing a `+refspec`, deleting or mirror-pushing a protected branch or an unknown one |
| `force-push`, `push-delete` | ask | Plain `--force`, or deleting a remote branch, on any other branch. `--force-with-lease` is allowed |
| `discard` | ask | `reset --hard`, `checkout --`/`.`, `restore`, `switch -f` or `clean -f` when there's uncommitted work to lose. Also `clean -x`, `stash drop`/`clear` and `branch -D` |
| `production` | ask | Deploys, remote database and infrastructure changes, package publishes and image pushes |
| `remote-code` | ask | `curl` or `wget` piped into a shell, or `bash <(curl …)` |
| `elevated` | ask | `sudo` or `doas` |
| `catastrophic-delete` | deny | `rm` of `/`, the home folder, or a top-level directory |
| `delete-outside` | ask | A recursive `rm` outside the project. Temp folders are fine |
| `context-files` | ask | Writes to `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, any `SKILL.md`, skills or agents folders, Cursor rules or Copilot instructions. This is how the hook enforces `gating-context-changes` |
| `client-settings` | ask | Writes to client settings such as `.claude/settings*.json`, `.cursor/*.json` or `.codex/config.toml` |
| `enforcement-files` | deny | Writes to these scripts, `.git/hooks`, `.githooks`, `.agents/policy.json` or `.cursor/hooks.json` |
| `mcp-high-risk` | ask | An MCP tool named for deploying, publishing, deleting, sending, merging or paying, or a SQL tool running data-changing SQL |
| `subagent-production` | ask | Handing a deploy or release to a subagent |
| `policy-error`, `policy-input` | ask | The hook itself failed, or couldn't read the event |

## Session hooks

These only add context. If one fails, the session carries on as if it weren't there.

| Event | What happens | Cost |
|---|---|---|
| Session start (Claude Code `SessionStart`, which also fires after compaction; Cursor `sessionStart`) | When the repo, or the main checkout of this worktree, has `.agents/STATE.md`, a summary goes into the context: objective, status, next actions, open blockers and other sessions' task files. A repo without STATE.md gets nothing | About 100–300 tokens per session start |
| End of a turn (Claude Code `Stop`, Cursor `stop`) | If this session changed files and STATE.md fell behind, the agent is asked once to update it. Once STATE.md has been updated in the session, it's asked again only after 30 more minutes of changes. It never asks twice in a row, or twice about the same STATE.md version | A short extra turn, rarely |
| Both of the above | This project's row in `~/.agents/memory/PROJECTS.md` is updated: path, objective, status and the date STATE.md changed. Rows for projects whose STATE.md is gone are dropped | None |
| A skill loads (Claude Code's `Skill` tool, or a read of a `SKILL.md` in either client) | One line is appended to `~/.agents/memory/skill-usage.tsv`: date, skill, project folder name and client. Nothing is logged until machine memory exists | None |

## Git hooks

| Hook | Checks |
|---|---|
| `pre-commit` | The identity, plus staged secret files and secret content, including generic `password = "…"` assignments |
| `commit-msg` | The identity |
| `pre-push` | The identity on every pushed commit. It also refuses non-fast-forward pushes to protected branches, and deleting them |

## Configuration

`scripts/config.json` has these keys:
- `identity` (`{name, email}`)
- `allowedEmailPatterns`
- `protectedBranches` (globs)
- `instructionWrites` (`"ask"` or `"allow"`)
- `mcp` (`"ask-high-risk"` or `"off"`)

A repo can override any key in `<repo>/.agents/policy.json`, for example to add protected branches. Agents can't write that file. Propose its contents, and the user creates it.

## Wiring

The pack installer (`maintaining-a-skill-library`) does all of this, backing up each file first:
- **Claude Code:** it merges `assets/claude-code.json` into the client's settings. That adds the `PreToolUse`, `SessionStart` and `Stop` hooks, plus `permissions.deny` rules for common secret files, which still apply if the hook can't start.
- **Cursor:** it merges `assets/cursor-hooks.json` into the client's `hooks.json`. Its `sessionStart` and `stop` entries don't fail closed, because they only add context.
- **Git hooks:** these are installed per repo (`committing-safely`).

## Limits

- If the hook can't start at all (no Node), Claude Code lets the call through, while Cursor's `failClosed` blocks it. If the hook starts but errors, it asks.
- Commands assembled at runtime, such as a variable holding a command name or a script that commits, can slip past the agent hook. The git hooks still check every commit and push.
- "ask" needs someone to answer. In non-interactive runs, check how your client treats it.
- This pack wires hooks into Claude Code and Cursor only. Agents in other clients follow the AGENTS.md lines on state and lessons by hand.
- The usage log counts loads in Claude Code and Cursor only, and it counts reading a SKILL.md in order to edit it as a load.
- The end-of-turn reminder sees changes through `git status`, so it does nothing outside a git repo.
- Anyone with write access can remove the hooks. Real protection also needs branch protection, scoped credentials and provider controls; see `setting-up-a-project`.
