# Client support

Read this when a skill must work in a particular client, when a client doesn't list a skill, or when installing a library.

This table was compiled in November 2026, and parts of it came from summaries of long documentation pages. Check the client's current docs before relying on any one detail.

## Contents
- Where each client looks
- Client-specific frontmatter and switches
- Anthropic platform limits
- Limits on the skill list
- Installing one library for every client
- Distribution over MCP

## Where each client looks

| Client | Project skills | User skills | Always-on file |
|---|---|---|---|
| Claude Code | `.claude/skills/`, including nested project folders and plugins | `~/.claude/skills/` | `CLAUDE.md`. It reads `AGENTS.md` only when there's no `CLAUDE.md`; otherwise put `@AGENTS.md` in `CLAUDE.md`. It doesn't scan `.agents/` |
| Codex | `.agents/skills/`, from the current directory up to the repo root | `~/.agents/skills/` | `AGENTS.md`, concatenated from the repo root down to the current directory. The default cap is 32 KiB (`project_doc_max_bytes`). The global file is `~/.codex/AGENTS.md` |
| GitHub Copilot | `.github/skills/` | `~/.copilot/skills/`, `~/.claude/skills/` | `AGENTS.md`, and `.github/copilot-instructions.md` |
| Cursor | `.cursor/skills/`, `.agents/skills/`, `.claude/skills/`, `.codex/skills/` | `~/.claude/skills/`, `~/.codex/skills/` | `AGENTS.md`, and `.cursor/rules/*.mdc` |
| Gemini CLI | `.gemini/skills/` or `.agents/skills/`, one level deep | `~/.gemini/skills/` or `~/.agents/skills/` | `GEMINI.md`, or `AGENTS.md` through the `context.fileName` setting |
| Claude apps (claude.ai) | Uploaded as a zip of the skill folder | – | Project instructions |

## Client-specific frontmatter and switches

| You want | Claude Code | Codex | Elsewhere |
|---|---|---|---|
| An explicit-only skill (the user starts it, and it's absent from the model's list) | `disable-model-invocation: true` | `agents/openai.yaml` containing `policy: { allow_implicit_invocation: false }` | Write "Only when the user asks for …" in the description |
| To hide it from the user's slash menu | `user-invocable: false` | – | – |
| To load it only when certain files are involved | `paths: ["src/api/**"]` | A nested `AGENTS.md` in that directory | – |
| To run it in an isolated subagent | `context: fork` | – | – |
| Extra trigger text | `when_to_use`, which counts toward the 1,536-character cap | – | – |
| To declare dependencies | `compatibility`, which is portable | `compatibility` | Claude.ai's help article lists a `dependencies` field (`python>=3.8, pandas>=1.5.0`). For portability, put the same text in `compatibility` |

Strict validators may report client-specific keys as unexpected. That's the price of explicit-only skills in Claude Code, which reads its switches only from frontmatter. Note the tradeoff and keep the key.

## Anthropic platform limits

These apply to the Claude API and claude.ai:
- `name` must not contain XML tags or the reserved words "anthropic" or "claude".
- `description` must not contain XML tags.

The claude.ai upload help describes the name as human-friendly, up to 64 characters ("Brand Guidelines"), and the description as up to 200 characters. A spec-format name (`brand-guidelines`) and a description of 200 characters or fewer satisfy both the help article and the spec.

## Limits on the skill list

- Each entry costs about 50–100 tokens.
- **Claude Code** fits all descriptions into about 1% of the context window, trimming the least-used skills' descriptions first. Description plus `when_to_use` is capped at 1,536 characters. Explicit-only skills are left out of the list.
- **Codex** caps the list at about 2% of the context window, or 8,000 characters.
- **Gemini CLI** only looks one level deep, so keep `skills/` flat.

## Installing one library for every client

Keep one canonical copy under git and link each client to it. The pack's installer, `python3 scripts/install.py`, does this after a dry run. The commands below show what it links, for setting up a client by hand. Each `ln -s` refuses to overwrite an existing path.

```bash
ln -s ~/.agents/skills ~/.claude/skills          # Claude Code; Copilot and Cursor read this path too
ln -s ~/.agents/AGENTS.md ~/.codex/AGENTS.md     # Codex
ln -s ~/.agents/AGENTS.md ~/.gemini/GEMINI.md    # Gemini CLI
# Claude Code: make ~/.claude/CLAUDE.md contain the single line  @~/.agents/AGENTS.md
```

For each repo that has its own skills:

```bash
mkdir -p .claude && ln -s ../.agents/skills .claude/skills      # Claude Code
mkdir -p .github && ln -s ../.agents/skills .github/skills      # Copilot
```

If the repo has no `CLAUDE.md`, add one containing the single line `@AGENTS.md`.

Afterwards, list the skills in each client to confirm they loaded. Cursor reads several locations, so also check that it doesn't list any skill twice.

## Distribution over MCP

MCP's Skills Extension (SEP-2640, finalised in September 2026) serves the same SKILL.md format as `skill://` resources, through `skills/list` and `skills/get`. Hosts must not fetch a skill's files before they're needed, and approval is tied to content digests. Client support is uneven, so for a personal library, git plus the filesystem is simpler.
