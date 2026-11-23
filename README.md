# agent-skills

A portable context pack for AI coding agents. It has four parts:
- one short instruction file that every agent loads
- 31 skills that load only when a task needs them
- hooks that enforce the rules that must never be broken
- per-project state and memory, so work carries over between sessions

The pack follows the open [Agent Skills](https://agentskills.io) format and the [AGENTS.md](https://agents.md) convention, so one copy serves Claude Code, Codex, Cursor, Gemini CLI and GitHub Copilot.

This README is for people. Agents get their instructions from `AGENTS.md` and the skills, and never need this file, though it works as a high-level overview if one does read it. The installer never links it anywhere.

## Contents
- [Quick start](#quick-start)
- [What's in the pack](#whats-in-the-pack)
- [How it works](#how-it-works)
- [The skills](#the-skills)
- [Installing](#installing)
- [Using it day to day](#using-it-day-to-day)
- [Changing the pack](#changing-the-pack)
- [Limits](#limits)
- [Troubleshooting](#troubleshooting)

## Quick start

1. Clone the pack somewhere permanent. Every client links to it, so moving it later means reinstalling.
   ```bash
   git clone https://github.com/cam-douglas/agent-skills.git ~/agent-skills
   cd ~/agent-skills
   ```
2. From the pack's root, preview what the installer would change. Nothing is touched until you pass `--apply`.
   ```bash
   python3 skills/maintaining-a-skill-library/scripts/install.py
   ```
3. Apply it:
   ```bash
   python3 skills/maintaining-a-skill-library/scripts/install.py --apply
   ```
4. Run every check:
   ```bash
   sh ~/.agents/skills/validating-skill-format/scripts/check-all.sh
   ```
5. Open each agent client and confirm that it lists the skills.
6. In each repo you work in, start `/setting-up-a-project`. It adds the repo's state folder, git safety hooks and any stack skills the repo needs.

## What's in the pack

```text
agent-skills/
├── AGENTS.md     the global contract every agent loads on every request (under 60 lines)
├── README.md     this file
└── skills/       31 skills, each with its own references, assets, scripts and evals
```

Everything else lives inside the skill that owns it:

| What | Where |
|---|---|
| Policy, session and git hooks | `skills/enforcing-rules-in-code/scripts/` |
| Installer | `skills/maintaining-a-skill-library/scripts/install.py` |
| Repo bootstrap | `skills/setting-up-a-project/scripts/bootstrap.sh` |
| Every check and test | `skills/validating-skill-format/scripts/check-all.sh` |
| Routing evals | `skills/evaluating-skills/scripts/route_eval.py` |
| State and memory templates | `skills/recording-memory/assets/` |
| Role subagents | `skills/running-role-pipeline/references/*-subagent.md` |
| The research behind the design | `skills/placing-context-by-tier/references/evidence.md` |

## How it works

### Context is loaded in tiers

Agents get worse as their context fills up, so the pack loads as little as possible on each request.

| Tier | What | When it loads | Cost |
|---|---|---|---|
| 0 | `AGENTS.md`, plus the skill list (each skill's name and description) | Every request | About 1,250 tokens for AGENTS.md, plus about 1,650 for the skill list |
| 1 | One skill's `SKILL.md` | When the task matches its description | About 350–1,500 tokens |
| 2 | The skill's references, assets and scripts | When a step needs them. Scripts run without being read | Nothing until used |
| 3 | State and memory | When resuming work or searching for an earlier decision. Agents treat these as data, not instructions | Only what's read |

### Three kinds of skill

- **Global (18):** the agent picks one from the skill list whenever a task matches. The pack keeps this number at about 20 or fewer, because routing accuracy falls as the list grows.
- **Stack (9):** `deploying-to-vercel` and `migrating-supabase-schema` for those platforms, plus seven SEO skills for any website repo: `auditing-site-seo`, `mapping-topic-clusters`, `writing-answer-first-content`, `building-three-tier-pages`, `establishing-eeat-signals`, `maintaining-content-freshness` and `earning-brand-mentions`. Between them they cover ten capabilities for AI search, each owned by one skill; `auditing-site-seo/references/search-landscape.md` maps them. Stack skills are linked only into the repos that use them, so other projects don't pay for their descriptions.
- **User-started (4):** `/launch-pipeline`, `/setting-up-a-project`, `/auditing-context-files` and `/maintaining-a-skill-library`. They're hidden from the model's list, and only you start them.

### Rules that must hold are enforced in code

A rule written in prose can be missed. So `AGENTS.md` states each critical rule in one line, and a hook enforces it.
- **Policy hook:** checks every tool call before it runs, and decides one of three things:
  - **deny:** never right, for example reading `.env` files or committing under the wrong identity
  - **ask:** you confirm first, for example production deploys or publishing
  - **allow:** everything else, silently
- **Git hooks:** check every commit and push, whoever makes them.
- **Session hooks:** keep the agent's view of the project's state current. See [Using it day to day](#using-it-day-to-day).

### State and memory

| Scope | Where | Holds |
|---|---|---|
| Project | `<repo>/.agents/STATE.md` | Where the work stands: objective, status, plan, files in use, blockers and next actions. It's overwritten as things change |
| Project | `<repo>/.agents/tasks/<id>.md` | One file per session, only while several sessions work in the repo at once |
| Project | `<repo>/.agents/memory/` | A `MEMORY.md` index, daily continuation logs, blockers, resolved blockers and runbooks |
| Project | `<repo>/docs/` | Plans, decision records, blueprints and role-pipeline workstreams |
| Machine | `~/.agents/memory/` | The same folders, for facts that hold everywhere: your standing preferences and this machine's tools. Also:<ul><li>`LESSONS.md`: lessons for the pack, gathered from every project</li><li>`PROJECTS.md`: every project's objective and status</li><li>`skill-usage.tsv`: one line per skill load</li></ul> |

### It improves itself, with you approving every change

1. **Agents file lessons.** When you correct something a skill should have covered, or a skill or hook misfires, the agent adds a lesson to `LESSONS.md` and carries on. If the same lesson is already open, it raises that lesson's *Seen* count instead of adding a duplicate.
2. **You review them.** `/maintaining-a-skill-library` groups the lessons, turns each one into a regression eval, and drafts the smallest fix.
3. **Every fix goes through a gate.** The agent proposes the change, a fresh session verifies it with the checks and evals, you approve it, and then it's applied and verified again. Nothing in the pack changes without your approval.
4. **Pruning uses real data.** The usage log shows which skills never load, so they can be deleted, merged or moved to stack scope.

## The skills

**Delivery**

| Skill | Use it for |
|---|---|
| `shaping-product-strategy` | Turning a raw product idea into an evidence-based blueprint before any code |
| `planning-phased-work` | Multi-phase projects, one verified phase at a time, ending with a checklist of the steps only you can do |
| `running-role-pipeline` | Sign-off from specialist roles (product, design, engineering, security, growth, project lead) |
| `delegating-to-subagents` | Splitting work into bounded tasks for subagents, and checking what they return |
| `committing-safely` | Any commit, merge, rebase, tag or push, under the agent identity and without secrets |
| `recording-memory` | Resuming work and recording state, blockers, decisions, runbooks and parallel tasks |
| `deploying-to-vercel` *(stack)* | Vercel deploys, linking, env pulls and failed builds |
| `migrating-supabase-schema` *(stack)* | Supabase migrations, and keeping local and remote migration history in sync |
| `auditing-site-seo` *(stack)* | Auditing a website for search and AI-answer visibility (SEO, GEO, AEO, AI Overviews), using a page checker, fixing client-side rendering, and writing a prioritised fix plan |
| `mapping-topic-clusters` *(stack)* | Planning a site's pages: pillar and cluster pages, query fan-out by intent, a glossary, real location pages and internal links |
| `writing-answer-first-content` *(stack)* | Page copy that snippets, voice assistants and AI answers can extract: a self-contained answer in the first 100 words, answers of about 50 words, tables for complex data, and first-party facts |
| `building-three-tier-pages` *(stack)* | Three-tier pages: a visible summary, depth in `<details>` accordions in the server HTML, and a JSON-LD graph that mirrors the page |
| `establishing-eeat-signals` *(stack)* | Entity and E-E-A-T signals: one brand-facts file for the brand, offerings and audiences, verifiable credentials, local identifiers, an insight register and trust pages |
| `maintaining-content-freshness` *(stack)* | Honest, automatic dates: one date source for visible dates, JSON-LD and sitemaps, change logs, IndexNow and a stale-page report |
| `earning-brand-mentions` *(stack)* | Earned, disclosed mentions on Reddit, YouTube, niche publications and review sites, aligned profiles, and AI citation tracking |

**Context files** (instructions, skills and hooks themselves)

| Skill | Use it for |
|---|---|
| `placing-context-by-tier` | Deciding where a rule or fact should live, and what it costs in tokens |
| `writing-agents-md` | Writing or trimming AGENTS.md, CLAUDE.md, GEMINI.md and nested files |
| `linking-context-files` | Splitting long files, adding references, keeping one home per fact |
| `enforcing-rules-in-code` | Turning a rule into a hook; it also holds the pack's own hooks |
| `creating-a-skill` | Building a new skill, evals first |
| `writing-skill-descriptions` | Descriptions that make a skill load when it should, and stay quiet when it shouldn't |
| `writing-skill-instructions` | Writing a skill's body: short steps, checks, examples and scripts |
| `validating-skill-format` | Spec and client checks, plus the pack's full test run |
| `evaluating-skills` | Routing and behaviour evals |
| `gating-context-changes` | The propose, verify, approve and apply gate |
| `improving-skills-from-failures` | Turning a lesson or failure into a small, evidence-backed fix |
| `vetting-third-party-skills` | Checking a skill from outside the pack before installing it |

**User-started.** In Claude Code, type the name as a slash command. In other clients, ask for the skill by name.

| Skill | What it does |
|---|---|
| `/setting-up-a-project` | Bootstraps a repo for agents, or migrates one that carries an older agent setup |
| `/launch-pipeline` | Runs the full product lifecycle, from intake to closure |
| `/auditing-context-files` | Audits every context file and proposes ranked changes, without editing anything |
| `/maintaining-a-skill-library` | Installs, restructures and prunes the library, and reviews lessons |

## Installing

### Requirements

- macOS or Linux. Windows isn't tested, and the shell scripts need a POSIX shell.
- Python 3.8 or later, for the installer, checks and evals.
- Node.js 18 or later, for the hooks and their tests.
- git 2.31 or later.

### What the installer changes

It previews by default and backs up every file it replaces as `<name>.bak-<timestamp>`. It never touches skills it doesn't own, and it never deletes memory.

| Location | Change |
|---|---|
| `~/.agents/AGENTS.md`, `~/.agents/skills/<name>` | Links to the pack (global skills only) |
| `~/.agents/memory/` | Created if missing: `MEMORY.md`, `LESSONS.md` and the memory folders |
| `~/.claude/CLAUDE.md` | Replaced with one line, `@~/.agents/AGENTS.md` |
| `~/.claude/skills/<name>` | Links to the global skills |
| `~/.claude/settings.json` | Adds the policy hook and the session hooks, plus deny rules for common secret files |
| `~/.claude/agents/`, `~/.cursor/agents/` | Links to the six role subagents |
| `~/.cursor/hooks.json` | Adds the policy hook and the session hooks |
| `~/.codex/AGENTS.md`, `~/.gemini/GEMINI.md` | Replaced with links to the global AGENTS.md, but only if those folders exist |
| The pack's own git hooks | Once the pack is a git repo: the git hooks, plus a pre-commit run of every check, so a broken skill can't be committed |

### Client support

| Client | Global instructions | Skills | Hooks |
|---|---|---|---|
| Claude Code | `~/.claude/CLAUDE.md` imports the global AGENTS.md | `~/.claude/skills/` | Policy, session and secret-file deny rules |
| Cursor | Reads each repo's AGENTS.md. It has no global file to link, so add the global AGENTS.md to its user rules yourself if you want it | Reads `~/.claude/skills/` | Policy and session |
| Codex | `~/.codex/AGENTS.md` | `~/.agents/skills/` | None |
| Gemini CLI | `~/.gemini/GEMINI.md`. In repos, point its `context.fileName` setting at AGENTS.md | `~/.agents/skills/` | None |
| GitHub Copilot | Reads each repo's AGENTS.md | Reads `~/.claude/skills/` | None |

In repos where the git hooks are installed, they cover every client, because they run on the commit itself. Any other agent that reads Agent Skills folders can use the pack too. Point its skills-folder setting at the pack's `skills/` folder, or list single skill folders to give it a subset; an orchestrator that delegates coding mostly needs the delivery skills.

Client details change often. `skills/validating-skill-format/references/clients.md` has the full table and the date it was compiled.

### Check after installing

- `check-all.sh` passes.
- Each client lists every skill exactly once, and the four user-started skills are missing from the model's list.
- In a repo with `.agents/STATE.md`, a new session already knows the objective without being told.
- Asking an agent to `cat .env` is refused.

### Updating, moving and uninstalling

- **Edits** take effect everywhere at once, because the clients link to the pack. Run the installer again after adding, renaming or removing a skill, or after changing a skill's scope.
- **Updating from GitHub:** run `git pull` in the pack, then the installer, in case skills were added, renamed or removed.
- **Uninstall:** preview with `install.py --uninstall`, then run it with `--uninstall --apply`. Afterwards, restore `~/.claude/CLAUDE.md` from its newest `.bak` copy.
- **Moving the pack:** uninstall, move the folder, then install again.

## Using it day to day

### Setting up a repo

Start `/setting-up-a-project`, or run the bootstrap yourself from the repo's root. It previews first, and `--apply` makes the changes.

```bash
sh ~/.agents/skills/setting-up-a-project/scripts/bootstrap.sh
```

It creates only what's missing, and it never overwrites a file:
- an `AGENTS.md` for the repo's own commands and rules, and a `CLAUDE.md` that points to it
- `.agents/STATE.md` and `.agents/memory/`
- a `docs/README.md` index
- `.gitignore` entries for secret files
- the git hooks
- links to any stack skills the repo uses. These point at this machine's pack, so they're kept out of commits. The SEO skills are linked into any repo that looks like a website, such as one with a framework config, an `index.html` or a `robots.txt`. If a website repo isn't detected, add an item that matches it to the skills' `detect` lists, then run the script again.
- `.cursorignore`, if you pass `--cursor`

Two choices are yours:
- **Commit `.agents/`?** Usually yes for a solo repo, so the state follows you between machines. Usually no for a shared repo.
- **Project hook settings,** such as extra protected branches. These go in `.agents/policy.json`, which you create yourself, because agents can't write it. Its keys are listed in `skills/enforcing-rules-in-code/references/policy-hook.md`.

### Working with agents

- **Resuming:** say "pick up where we left off". The agent reads STATE.md and continues from the next recorded action. In Claude Code and Cursor, a summary of STATE.md is already in the agent's context when each session starts. Claude Code adds it again after compaction.
- **End-of-turn reminder:** if a session changed files but STATE.md fell behind, the agent is asked once to update it. After an update, it isn't asked again until 30 more minutes of changes have gone by, and it's never asked twice in a row.
- **Parallel sessions:** several sessions in one repo, or in its worktrees, each keep their own `.agents/tasks/<id>.md`, and STATE.md lists them.
- **Across projects:** `~/.agents/memory/PROJECTS.md` lists every project with a STATE.md, the most recently changed first.

### When a hook stops something

- **A denial is final.** The message names the rule and the safe alternative.
- **An ask** waits for your yes.
- **Every rule and its alternative** is listed in `skills/enforcing-rules-in-code/references/policy-hook.md`.
- **A false positive in the secret scan:** add `agent-policy: allow-secret` to that line.

### Lessons

Agents add lessons to `~/.agents/memory/LESSONS.md` as they go. Start `/maintaining-a-skill-library` and ask for a lesson review when five or more are open. An agent that files the fifth lesson tells you so.

To see which skills actually get used:

```bash
cut -f2 ~/.agents/memory/skill-usage.tsv | sort | uniq -c | sort -rn
```

## Changing the pack

- **Use the gate.** Once installed, the policy hook asks you before any agent writes to `AGENTS.md` or a skill, and it refuses edits to the hooks themselves. Hook changes are yours to make by hand. Test them with `node --test skills/enforcing-rules-in-code/scripts/*.test.mjs`.
- **Run every check** with `sh skills/validating-skill-format/scripts/check-all.sh`. It runs the library checker and every bundled test, in a few seconds. Once the pack is a git repo and you've rerun the installer, it also runs before every commit.
- **Add a skill** with `creating-a-skill`: evals first, then the skill, then the gate. Keep the number of global skills at about 20 or fewer, counting your own skills from outside the pack. To limit a skill to the repos that use a platform, give it stack scope:
  ```yaml
  metadata:
    scope: project
    detect: vercel.json .vercel package.json:@vercel/
  ```
  Each `detect` item is a path in the repo, or `<file>:<text>`, meaning that file contains that text.
- **Routing evals** check that each request loads the right skill.
  1. Build the prompt:
     ```bash
     python3 skills/evaluating-skills/scripts/route_eval.py prompt . --extra ~/.claude/skills > prompt.txt
     ```
  2. Give `prompt.txt` to a fresh session of the model you're testing. Save its JSON reply as `reply.json`.
  3. Score the reply:
     ```bash
     python3 skills/evaluating-skills/scripts/route_eval.py score . reply.json
     ```

  The baseline to compare against is in `skills/evaluating-skills/references/routing-baseline.md`. In the latest runs, the largest and mid-size models routed all 90 cases correctly. The smallest routed 88 of 92, after two cases were added. Every model kept every near miss quiet. `route_eval.py lexical .` is a free stand-in for spotting changes between real runs.
- **The agent's git identity** is set in `skills/enforcing-rules-in-code/scripts/config.json`, and nowhere else. The hooks refuse commits under any other address except GitHub noreply addresses.

## Limits

- **Hooks are guardrails, not a security boundary.** Anyone with write access can remove them. Real protection comes from branch protection, scoped credentials and your providers' own controls.
- **Codex, Gemini CLI and Copilot get no agent hooks from this pack.** Agents there follow the AGENTS.md lines by hand. Git hooks still cover their commits.
- **The usage log** only counts loads in Claude Code and Cursor. It also counts an agent opening a SKILL.md to edit it.
- **"Ask" needs someone to answer.** Check how your client handles it in non-interactive runs.
- **Synced folders.** If the pack lives in iCloud Drive, Dropbox or OneDrive, set it to stay downloaded. Otherwise a hook can stall while a file downloads.

## Troubleshooting

| Symptom | What to check |
|---|---|
| A client doesn't list a skill | `skills/validating-skill-format/references/clients.md` for that client's folders. Then run the installer again |
| A skill is listed twice | Two folders the client reads both hold it. Keep the pack's link, and remove the other copy |
| The wrong skill loads | Run the routing eval, then `writing-skill-descriptions` |
| A hook blocked legitimate work | The rule named in the message, in `policy-hook.md`. For a repo-specific need, add `.agents/policy.json` yourself |
| Hooks never run, or Cursor blocks every action | Node isn't on the client's `PATH`. Check with `node --version` |
| Hooks are slow or time out | The pack is in a synced folder that isn't kept downloaded |
| `install-git-hooks.sh` reports a kept hook | The repo already had its own hook. Add the line it prints to that hook by hand |

## License

MIT. See [LICENSE](LICENSE).
