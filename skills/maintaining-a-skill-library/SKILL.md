---
name: maintaining-a-skill-library
description: Sets up, restructures and prunes a skill library and reviews the lessons agents filed in LESSONS.md, covering global, stack and project scope, linking one library into every client, routing past about 20 skills, and pruning on usage. Only when the user asks to set up, restructure, prune or review their library or its lessons. Not for one skill's content, which is writing-skill-instructions.
disable-model-invocation: true
---

# Maintaining a skill library

Keep one canonical library and link every client to it. Instructions live in that one global library. Each project holds only its own facts, skills and state.

## Contents
- Layout
- Setting up or restructuring
- Reviewing lessons
- Routing as the library grows
- Pruning, every quarter

## Layout

```text
~/.agents/                   ← links into the pack's git source
├── AGENTS.md                ← tier 0: global rules and the skill index (≤60 lines)
├── SKILLS.md                ← the catalog of every skill, generated; read on demand, never always-on
├── skills/<gerund-name>/    ← flat; the folder name equals the frontmatter name. Stack skills aren't linked here
│   └── SKILL.md, references/, assets/, scripts/, evals/
└── memory/                  ← machine memory (tier 3): MEMORY.md, LESSONS.md, PROJECTS.md,
                               skill-usage.tsv and the memory folders

<any repo>/
├── AGENTS.md                ← project facts only (≤60 lines)
├── CLAUDE.md                ← one line: @AGENTS.md
├── .agents/skills/          ← this repo's own skills, plus links to the stack skills it uses
├── .agents/STATE.md         ← live state (tier 3); .agents/tasks/ while sessions run in parallel
├── .agents/memory/          ← project memory (tier 3)
└── <subsystem>/AGENTS.md    ← optional; the closest file wins
```

## Setting up or restructuring

1. **Inventory.** List every skill in every client's location, and every always-on file. `validating-skill-format` lists those locations in its client reference.
2. **Choose a scope for each skill.**
   - **Global:** useful in any repo. Its description costs tokens in every session of every project.
   - **Stack:** tied to a platform only some repos use, such as a hosting provider, database or email service. Keep it in the pack with `metadata` `scope: project` and `detect:`, a space-separated list where each item is a repo path or `<file>:<text>` (that file contains that text). The installer skips it, and `/setting-up-a-project` links it into each repo where an item matches. To make one global on a single machine instead, put its name on a line of `~/.agents/global-skills.txt`.
   - **Project** (`.agents/skills/`): specific to one repo.
3. **Install with the bundled installer.**
   - `python3 scripts/install.py` shows every change without making it.
   - `--apply` makes the changes, and `--uninstall` reverses them.

   The installer links `AGENTS.md`, `SKILLS.md` and each global skill into `~/.agents/`. It then links them into each client it finds: skills, role subagents, global instruction files, and the policy and session hooks. It also creates machine memory, backs up every file it replaces, and leaves alone any skills it doesn't own. Once the pack is a git repo, it adds a pre-commit hook to the pack that runs `check-all.sh`, so a broken skill can't be committed.

   Afterwards, confirm that each client lists every skill exactly once. If the pack lives in a synced folder (iCloud, Dropbox, OneDrive), keep it downloaded, or the hooks can stall waiting for a file.
4. **Update the indexes.** Update the AGENTS.md index (`writing-agents-md`), then regenerate the catalog with `python3 scripts/skills_catalog.py <pack-root>`. It builds `SKILLS.md` from every skill's frontmatter and files, so never edit that file by hand. `check-all.sh` fails while the catalog is out of date.
5. **Check the budget,** and restructure routing if needed (see *Routing as the library grows*).
6. **Run every check:** `scripts/check-all.sh` in `validating-skill-format`.
7. **Propose the result** through `gating-context-changes`, because it changes live configuration.

## Reviewing lessons

Agents in every project file lessons in `~/.agents/memory/LESSONS.md`. Review them when the user asks, and suggest a review when five or more are open.

1. **Read the open lessons.** Group them by the file they would change. Within a group, merge duplicates and add up their *Seen* counts.
2. **Rank the groups.** Lessons seen in several projects come first, then anything about secrets, git or production. A lesson seen once with thin evidence can wait for a second sighting, unless the user wants it now.
3. **Run `improving-skills-from-failures` on each group:** diagnose the layer, add a regression eval case, and draft the smallest edit. Some lessons need no edit to the pack: a lesson that only matters in one repo moves to that repo's memory.
4. **Propose each edit as its own change** through `gating-context-changes`, with eval results from before and after.
5. **Close each lesson.** An applied lesson moves to *Done* with the date it was applied. A rejected one moves there with the reason, so it isn't filed again.

## Routing as the library grows

| Skills the agent can load itself | What to do |
|---|---|
| About 20 or fewer | One flat index with distinct descriptions |
| About 20–30 | Group the index by domain, so the agent picks a group and then a skill. This coarse-to-fine routing recovered 9–40 points. Also make more workflows explicit-only, move stack skills to stack scope, and merge skills that overlap |
| More than about 30 | Selection accuracy keeps falling: above 90% at about 20 skills, roughly 20% at 200. Move rarely used skills to project or stack scope, or make them explicit-only. Use the client's skill or tool search if it has one |
| About 100 or more | Flat retrieval degrades. Prune and merge, or split the library by domain |

## Pruning, every quarter

1. **Gather usage.**
   - `~/.agents/memory/skill-usage.tsv` has one line per skill load: date, skill, project and client. Count loads with `cut -f2 ~/.agents/memory/skill-usage.tsv | sort | uniq -c | sort -rn`. A skill missing from that list never loaded on this machine.
   - Transcripts and eval runs show which references those runs actually read.
   - `LESSONS.md`, open and done, shows which skills keep failing.
2. **Find overlaps.** The library check reports pairs of descriptions that look alike. Read each flagged pair side by side.
3. **Decide what to do with each skill:**

   | Evidence | Action |
   |---|---|
   | It never triggered in the period, and its own evals don't trigger it | Delete it. If the user starts it deliberately, make it explicit-only instead |
   | It loads only in repos that use one platform | Give it stack scope |
   | It overlaps a sibling | Merge the two, or sharpen both "Not for" sentences |
   | It keeps collecting lessons | Review them together. If they point at its structure, rewrite it through the gate, with every eval |
   | Every run reads the same reference | Move that reference's content into SKILL.md |
   | No run uses some SKILL.md content | Move that content to a reference, or delete it |
   | A newer model already knows the content | Delete it, then re-run the evals to confirm |
   | Facts are outdated (versions, flags, URLs) | Update them from the source |
4. **Propose each deletion or merge as its own change** through `gating-context-changes`, with eval results from before and after.

## Never

- Copy the library into each project.
- Keep two copies of a skill in different clients' folders.
- Mix state or logs into the instruction tree.
- Delete a skill without checking its evals and its usage.
- Merge skills by pasting one after the other. Rewrite the merged procedure, and give it a new description.
