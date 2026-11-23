---
name: committing-safely
description: Makes git commits, merges, rebases, tags and pushes under the anonymous agent identity, and keeps secrets out of history. Use for any git operation that writes a commit or tag, before staging files that might contain credentials, or when a git hook blocks an action. Not for commit-message style or branching strategy.
compatibility: Requires git. Repository hooks enforce the same rules where installed.
---

# Committing safely

Where hooks are installed, they enforce these rules; this file explains them. The identity has one home, `scripts/config.json` in `enforcing-rules-in-code`, and a test fails if this file and that one disagree.

## Procedure

0. Once per repo, run `sh ~/.agents/skills/enforcing-rules-in-code/scripts/install-git-hooks.sh` from inside the repo. Running it twice is harmless, so run it whenever you're unsure. It installs pre-commit, commit-msg and pre-push hooks that check the identity, staged secrets and pushes to protected branches. It never overwrites a hook that's already there. If it reports one, tell the user.

1. Review what's staged:
   ```bash
   git diff --cached --name-only
   ```
   Unstage (`git restore --staged <path>`) any of these: `.env*` files (except `.env.example`), `.netrc`, `.npmrc`, `.pypirc`, private keys, or credential JSON.
2. Commit using exactly this command, changing only the message:
   ```bash
   GIT_AUTHOR_NAME='Claude Agent' GIT_AUTHOR_EMAIL='cursoragent@noreply.github.com' \
   GIT_COMMITTER_NAME='Claude Agent' GIT_COMMITTER_EMAIL='cursoragent@noreply.github.com' \
   git commit -m "<message>"
   ```
   Put the same four variables before `merge`, `rebase`, `cherry-pick`, `pull` (when it merges), `tag -a` and `notes`.
3. Check the result:
   ```bash
   git log -1 --format='%an <%ae> | %cn <%ce>'
   ```
   Both halves must show the anonymous identity. If either doesn't, run `git commit --amend --no-edit --reset-author` with the four variables from step 2, then check again.
4. Push only once step 3 passes.

## Never

- Never change the identity with `git config user.name` or `git config user.email`, at any scope. An email configured on the host is not permission to use it.
- Never use any other email. The only other one allowed is a `*@users.noreply.github.com` address.
- Never use `--no-verify`, and never edit a hook to get past it. If a hook denies an action, stop and report the hook's message.
- Never print a secret when reporting a failed scan. Give only the file path and the rule.
