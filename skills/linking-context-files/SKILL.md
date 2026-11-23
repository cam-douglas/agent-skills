---
name: linking-context-files
description: Applies the conventions for how agent context files point to each other, covering conditional pointers, one-hop references, one home per fact, purpose-first openings and tables of contents. Use when splitting a long file, adding references, or fixing duplicated or drifting facts. Not for a skill's content (writing-skill-instructions) or doc indexes in AGENTS.md (writing-agents-md).
---

# Linking context files

Agents decide whether to open a file from two things: the pointer to it, and its first few lines. Make both of them do that job.

## Conventions

1. **Point with a condition.** Write "When the final phase is verified, copy `assets/final-checklist.md`", not "See also final-checklist.md". The condition lets the agent decide without opening the file.
2. **Stay one hop from SKILL.md.** SKILL.md may point to a reference, but a reference never points to another reference. Agents often preview nested files, for example with `head`, and miss the rest.
3. **Use relative paths from the skill root,** such as `[the guide](references/guide.md)` or `scripts/extract.py`.
4. **Give every fact one home.** Everything else points to that home by name. Copies drift: one identity rule copied into 14 files ended up disagreeing with itself.
5. **Name files for what they do.**
   - Skills use kebab-case, preferably gerunds: `committing-safely`, `processing-pdfs`.
   - Each reference file covers one topic and is named for it: `finance.md`, `forms.md`.
   - Mention a skill by its bare name in backticks. Mention a file by its path relative to the file doing the pointing.
6. **Put the purpose first.** Open every file with what it's for and when to read further, so the first 10 lines are enough to decide. Give any file over 100 lines a table of contents.
7. **Run scripts, don't read them.** "Run `scripts/check.sh`" means only the output enters context. Say "read" only when the code itself is the reference.
8. **Skills compose by name, not by link.** A skill can't import another skill, but it can name one (for example, "use `planning-phased-work`"), and the agent loads it if it fits. Don't link into another skill's folder.
9. **Keep each reference focused.** Agents load references on demand, so smaller files use less context.

## Procedure: splitting a file that's too long

1. List the file's sections. For each, note when it's needed: on every run, at one step, in one case, or never.
2. Keep the every-run sections in place.
3. Move each one-step or one-case section to its own file: `references/` for documentation, `assets/` for templates and data.
4. Delete the never-needed sections.
5. Replace each moved section with a one-line conditional pointer at the step where it's needed.
6. Add a table of contents to any new file over 100 lines.
7. Check that every link resolves. `validating-skill-format` does this.

## Procedure: fixing a duplicated fact

1. Find every copy, for example with `grep -rn "<distinctive text>"` across the context files and scripts.
2. If the copies disagree, ask the user which value is right. Don't pick one yourself.
3. Choose the one home, which is the file whose job the fact belongs to. If code enforces the fact, the code is the home.
4. Replace the other copies with pointers, and propose the change through `gating-context-changes`.

## Never

- Chain references, as in A → B → C.
- Point to a file without saying when to follow the pointer.
- Keep a second copy of a rule "for convenience".
