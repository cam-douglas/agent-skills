---
name: deploying-to-vercel
description: Deploys a Next.js app to Vercel through Git integration or the Vercel CLI, links a clone to its project, pulls env vars for local development and debugs failed builds. Use when a Vercel project is in scope, for preview or production deploys, vercel link or env pull, or when production differs from local. Not for apps hosted elsewhere.
metadata:
  scope: project
  detect: vercel.json .vercel package.json:@vercel/
---

# Deploying to Vercel

Prefer the Git flow when the repo is connected: the default branch builds Production, and every other branch or PR builds a Preview. Use the CLI for previews from a local tree.

## Procedure

1. Build locally first with `npm run build`, or the project's own build script.
2. **Preview through Git.** Commit (`committing-safely`) and push a branch. Confirm the deployment lists the expected commit.
3. **Preview through the CLI.** Run these from the repo root, where `.vercel/` lives once the clone is linked:
   - `vercel whoami`, or `vercel login` if that fails
   - `vercel link`, once per clone (add `--repo` in a monorepo)
   - `vercel`

   Use `npx vercel …` when the CLI isn't installed globally.
4. **Production needs the user's go-ahead for this deploy.** Either merge or push to the production branch, or run `vercel --prod` once the user has said yes. The policy hook asks them to confirm `--prod`, `promote` and `rollback`.
5. **Env for local development.** Run `vercel env pull .env.local`, and let the user check the values. Only `NEXT_PUBLIC_*` values reach the client. Never print or commit env files.
6. **MCP.** If a Vercel MCP server is available and authenticated, use it for read-only queries such as projects, deployments and logs. Otherwise use the CLI and the dashboard.

## Checks

The dashboard shows a successful build for the expected commit or upload, and the preview URL loads.

## Gotchas

- **Wrong team or project.** Run `vercel whoami`, then `vercel link` again.
- **A CLI deploy uploads the working tree**, uncommitted changes included. Know what you're shipping.
- **CLI flags change between versions.** Check `vercel <command> --help` or https://vercel.com/docs/cli.
