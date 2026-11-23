# LESSONS

Lessons that should change the skill pack: a skill, `AGENTS.md` or a hook. Any agent, in any project, adds one when:
- the user corrects something a skill or AGENTS.md should have covered
- a skill loads when it shouldn't, stays silent when it should load, or leads to a wrong result
- a hook blocks the right action, or lets a wrong one through

A lesson that matters in one repo only goes in that repo's memory instead. Never record secret values.

**Adding one.** First search for the same lesson: `grep -n -i '<skill or keyword>' ~/.agents/memory/LESSONS.md`. If it's already open, add the project and date to its *Seen* line rather than writing a duplicate. Otherwise append a new entry under *Open*, then carry on with your task: lessons are applied later, through `/maintaining-a-skill-library` and the gate, never mid-task. If five or more lessons are now open, tell the user that `/maintaining-a-skill-library` can review them.

**Entry format:**

```markdown
### YYYY-MM-DD · <skill, file or hook> · <the lesson, in one line>
- Seen: <count> (<project> YYYY-MM-DD, …)
- What happened: <the request, what the agent did, what it should have done>
- Evidence: <the user's correction in a few words, a failing command, or an eval case>
- Smallest fix: <a line, step, example or "Not for" clause; or "unsure">
```

## Open

## Done
Move an entry here, as one line, once it's applied or rejected:
`YYYY-MM-DD · <the lesson> → applied YYYY-MM-DD | rejected: <why>`
