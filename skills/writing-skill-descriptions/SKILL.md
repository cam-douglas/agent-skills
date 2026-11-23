---
name: writing-skill-descriptions
description: Writes and tunes the name and description that decide whether an agent loads a skill, using what, when and not-for sentences that stop sibling skills shadowing each other. Use when writing a description, when a skill triggers on the wrong tasks or never, or when two skills look alike. Not for the instructions inside a skill, which is writing-skill-instructions.
---

# Writing skill descriptions

Skills usually fail at routing, not content.
- In one vendor's evals, a skill went uninvoked in 56% of runs.
- In a 202-skill library, pass rates fell 21 points, and most of that drop came from the agent picking the wrong skill or none.

The name and description are all the agent sees before it chooses.

## Formula

> [What it does, with the trigger words first]. Use when [situations, phrasings, file types]. Not for [the nearest look-alike, naming the skill to use instead].

- **Write in the third person:** "Extracts…" or "Writes…", never "I" or "you".
- **Put trigger words first.** Use the nouns and verbs a real request would contain, such as PDF, form, migration or AGENTS.md.
- **Aim for 200–400 characters.** The spec allows 1,024, but clients cap the total size of the skill list, and some cap a single description lower. `validating-skill-format` lists each client's limits. If a client you target caps descriptions at 200 characters, stay under that.
- **Write a "Not for" sentence** that names the sibling most likely to be confused with this skill. This sentence is what stops one skill shadowing another.

Good: "Extracts text and tables from PDF files, fills PDF forms, and merges multiple PDFs. Use when working with PDF documents or when the user mentions PDFs, forms, or document extraction."

Poor: "Helps with PDFs."

## Name

- 1–64 characters: lowercase letters, digits and single hyphens.
- No hyphen at the start or end.
- It must match the folder name.
- Prefer a gerund that says what the skill does, such as `processing-pdfs` or `committing-safely`.

## Procedure

1. List the 3–5 skills closest to this one: same domain, shared words.
2. Write the description using the formula. Make its first clause clearly different from the first clause of every sibling.
3. Read all the sibling descriptions together, the way the agent will. If two could match the same request, sharpen both "Not for" sentences, or merge the skills.
4. Decide how it's invoked. A workflow the user starts, such as a release, an audit or a launch, should be explicit-only.
   - `validating-skill-format` lists each client's switch for this.
   - Explicit-only skills drop out of the skill list entirely, so they cost nothing until called.
5. Test with the eval prompts and their near misses (`evaluating-skills`). When routing is wrong, fix the description, not the body.

## Never

- Describe the topic instead of the task, as in "Information about our database".
- Copy a sibling's wording.
- Put XML tags or angle brackets in a name or description.
- Lean on emphasis such as "ALWAYS use this skill". It makes modern models over-apply the skill without making routing any more precise.
