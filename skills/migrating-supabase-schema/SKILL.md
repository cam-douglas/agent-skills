---
name: migrating-supabase-schema
description: Writes Supabase SQL migrations in the repo and verifies local against remote migration history for a linked hosted project. Use when tables, RLS policies, functions or indexes must change on a Supabase project, or when migration history looks out of sync. Not for local-only SQL experiments or Postgres hosted elsewhere.
metadata:
  scope: project
  detect: supabase/config.toml supabase/migrations package.json:@supabase/
---

# Migrating a Supabase schema

The files in `supabase/migrations/YYYYMMDDHHMMSS_*.sql` are the source of truth for the remote schema history. A `supabase/schema.sql`, if there is one, is a reference dump, not history.

## Procedure

1. **Check the CLI works:** `supabase --version`. Use whichever form the host has, `supabase` or `npx supabase`. On macOS, if the binary is killed as soon as it starts, see [references/macos-cli.md](references/macos-cli.md).
2. **Create the file with the CLI:** `supabase migration new <descriptive_name>`. Never make up a timestamp.
3. **Write the DDL.** Make it safe to re-run where you can. If Postgres rejects `CREATE POLICY IF NOT EXISTS`, use `DROP POLICY IF EXISTS` followed by `CREATE POLICY`, as the existing migrations do.
4. **Applying it to the remote database is a production-class change.** Run `supabase db push --linked --yes` only when the user has explicitly authorized it for this change. Where the policy hook is installed, it asks the user to confirm before the command runs.
5. **Verify** with `supabase migration list --linked`: every local version must also appear in the Remote column. For a second check, run this query:
   ```sql
   select version, name from supabase_migrations.schema_migrations order by version;
   ```

## Gotchas

- When remote-only history has to be pulled into files, use `supabase migration fetch --linked`.
- `supabase migration repair` rewrites the history. Read its `--help`, explain the risk, and leave running it to the user. The hook asks before it runs.
- Prefer the CLI to a Supabase MCP server that isn't registered or authorized.
- If the vendor's own Supabase skill is installed, use it for product patterns. This skill covers the migration workflow.
