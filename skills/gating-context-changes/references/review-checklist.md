# Review checklist

Read this when you're verifying or approving a proposal. Each item must be ticked, or its exception explained in the proposal.

## Evidence
- [ ] The failure or finding behind the change is real and has been reproduced, not just imagined.
- [ ] The evals ran in fresh sessions, with and without the change, on each model in use, and the results are attached.
- [ ] No eval case was deleted or weakened to make the set pass.

## Placement and size
- [ ] Each fact sits in the latest tier that still gets it read.
- [ ] Always-on files are 60 lines or fewer each.
- [ ] Skill bodies are under 500 lines and 5k tokens, and ideally under 200 lines.
- [ ] No fact now lives in two places.

## Routing
- [ ] Each new or changed description follows the what, when and not-for pattern.
- [ ] No description overlaps a sibling's.
- [ ] The agent can load about 20 or fewer skills by itself.
- [ ] Workflows the user starts are explicit-only.
- [ ] The always-on index matches the skills that exist.

## Content
- [ ] The change fills a gap the model has. Nothing in it is discoverable or general knowledge.
- [ ] Every step is an action, and every check can be run.
- [ ] Every pointer says when to follow it.
- [ ] References stay one hop from SKILL.md.

## Safety
- [ ] No secret values, personal data or private paths.
- [ ] Scripts were read line by line and their dependencies are pinned.
- [ ] No network calls or file writes outside the stated scope.
- [ ] Rules that must hold are enforced in code, and their prose is one line.
- [ ] Any third-party content was vetted first (`vetting-third-party-skills`).

## Rollback
- [ ] The proposal says how to undo the change, and the undo has been checked or is trivial.
