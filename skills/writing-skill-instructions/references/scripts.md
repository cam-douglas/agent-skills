# Bundling scripts in a skill

Read this before adding a file to a skill's `scripts/` folder.

## When a script beats prose

Write a script when:
- the step must give the same result every time (validation, formatting, conversion, parsing)
- the prose version would be long or fragile, or easy to get subtly wrong
- the output is all the agent needs (scripts are run, not read, so only their output costs tokens)

Otherwise, prefer instruction-only skills. In a scan of 31k marketplace skills, those that bundled scripts were 2.12 times more likely to contain vulnerabilities.

## Rules

From the Agent Skills spec:
- **Self-contained, or with documented dependencies.** Put requirements in the `compatibility` frontmatter field, such as "Requires Python 3.10+ and jq", and in the script's header.
- **Helpful error messages** that say what failed and what to do next.
- **Edge cases handled gracefully:** missing files, empty input, the wrong working directory.
- **A language the client supports.** Python, Bash and JavaScript/Node are common. Document-processing skills, for example, often use Python (pandas, numpy, matplotlib), Node.js, file-editing packages and visualisation tools.

From practice:
- **Concise, structured output:** a one-line summary, with details only on failure. Long output costs context.
- **Non-interactive.** No prompts. Use flags for anything optional, and exit non-zero on failure.
- **No secret values in the output.** Refer to paths and rule IDs instead.
- **Safe to re-run** if it changes files.
- **An exact command in SKILL.md,** such as "Run `python3 scripts/check.py <dir>`".
- **A test:** either a small test file next to the script, or a run against an input known to be bad.
