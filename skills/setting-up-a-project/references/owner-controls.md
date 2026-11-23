# Owner-side controls

Read this at step 9 of the setup. Each control needs someone with admin rights on the repo or the provider. Agents only list them, as deferred human actions in the setup proposal or in the final checklist from planning-phased-work.

- **Protect the default branch.** Require pull requests, review and passing CI. Block force pushes and deletion.
- **Turn on secret scanning and push protection** in the repository's security settings.
- **Restrict who can change the agent's controls:** AGENTS.md, `.agents/policy.json`, the CI workflows and the hook wiring. Use a CODEOWNERS file plus required review.
- **Keep deploy and database credentials in CI or with the provider.** Never keep them in the repo, or anywhere on disk that an agent can reach.
- **Vercel:** deploy to production through the Git integration, or from a CLI session the owner runs.
- **Supabase:** run `db push` and `migration repair` in a session the owner runs, or in CI.
- **Other providers:** use scoped tokens with the least privilege the task needs. Record env-var names only.

Until the owner has done these, treat them as not configured. The local hooks are then the only enforcement.
