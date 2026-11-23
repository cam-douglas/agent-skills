---
name: improving-skills-from-failures
description: Turns an observed agent failure, a repeated user correction or an eval regression into a small, evidence-backed edit to the skill or context file responsible, rather than a rewrite. Use when a skill misfired or was ignored, the user repeats a correction that should stick, or evals regressed. Not for creating a skill from scratch, which is creating-a-skill.
---

# Improving skills from failures

Treat context as an evolving playbook that is generated, reflected on and curated. Small edits based on failures you actually observed improve agents. Full rewrites lose accumulated detail, a problem called "context collapse". Every edit goes through the gate.

## Where failures come from

- **Mid-task, in any project:** don't edit the pack. Add a lesson to `~/.agents/memory/LESSONS.md`, following its header, and carry on with the task.
- **A lesson review** (`/maintaining-a-skill-library`): each open lesson, or group of lessons about one file, goes through the procedure below. The lesson is the failure report's first draft.
- **An eval regression, or the user asking to fix a skill now:** start at step 1.

## Procedure

1. **Capture the failure with evidence** in [assets/failure-report.md](assets/failure-report.md):
   - the request
   - what the agent did
   - what it should have done
   - which files were loaded

   A transcript excerpt or a failing eval case will do.
2. **Diagnose which layer failed:**

   | Symptom | Likely cause | Fix with |
   |---|---|---|
   | The skill didn't load when it should have | The description doesn't match the request's wording, or a sibling skill shadowed it | The description (`writing-skill-descriptions`) |
   | The wrong skill loaded | The two skills' descriptions overlap | A "Not for" sentence in both descriptions, or a merge |
   | The skill loaded, but a step was skipped or done wrong | A step is missing or ambiguous, or the detail is buried in a reference | The body (`writing-skill-instructions`) |
   | The steps were right, but an exact value was wrong (a format, flag or path) | Detail a checker needs is missing | The body or a reference |
   | A rule was broken even though it's written down | Prose can't guarantee a rule | Code (`enforcing-rules-in-code`) |
   | The agent ignored the always-on file | The file is too long, the rule is buried mid-file, or another line contradicts it | AGENTS.md (`writing-agents-md`) |
   | The model lacks the knowledge entirely | No skill covers it | A new skill (`creating-a-skill`) |
3. **Add a regression case** that reproduces the failure to `evals/evals.json`.
4. **Propose the smallest edit that fixes it:** change or add a line, a step or a "Not for" clause. If something in the file caused the failure, delete it. Don't restructure the file.
5. **Gate the edit** (`gating-context-changes`). The verifier runs every eval, including the new case.
6. **After approval,** apply the edit. The gate records the outcome and moves the lesson, if there is one, to *Done*.

## Never

- Rewrite a whole skill in response to one failure.
- Generalise from a single case without adding a regression eval.
- Patch the symptom in the always-on file when the skill is the cause.
- Accept an edit you proposed yourself without the gate.
- Edit the pack in the middle of other work. File a lesson instead.
