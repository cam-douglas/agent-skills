#!/bin/sh
# Installs pre-commit, commit-msg and pre-push hooks that run git-guard.mjs.
# Run from inside the repository. An existing hook that differs is kept and reported, never overwritten.
#   sh install-git-hooks.sh                   the three hooks
#   sh install-git-hooks.sh --check "<cmd>"   pre-commit also runs <cmd> from the repo root, e.g. the repo's own checks
set -eu

SCRIPT="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)/git-guard.mjs"
CHECK=""
if [ "${1:-}" = "--check" ]; then
  CHECK="${2:?usage: sh install-git-hooks.sh [--check <command>]}"
fi
command -v node >/dev/null 2>&1 || { echo "install-git-hooks: node is required" >&2; exit 1; }
# Follows linked worktrees and core.hooksPath.
HOOKS=$(git rev-parse --path-format=absolute --git-path hooks)
mkdir -p "$HOOKS"

status=0
for pair in pre-commit:commit commit-msg:identity pre-push:push; do
  hook=${pair%%:*}
  mode=${pair#*:}
  plain=$(printf '#!/bin/sh\nexec node "%s" %s' "$SCRIPT" "$mode")
  body=$plain
  if [ "$hook" = pre-commit ] && [ -n "$CHECK" ]; then
    body=$(printf '#!/bin/sh\nnode "%s" %s || exit 1\nexec %s' "$SCRIPT" "$mode" "$CHECK")
  fi
  dst="$HOOKS/$hook"
  if [ -e "$dst" ]; then
    current=$(cat "$dst")
    [ "$current" = "$body" ] && continue
    if [ "$current" != "$plain" ]; then # only this script's own plain hook is ever replaced
      echo "install-git-hooks: kept your existing $dst; add what this hook would run to it:" >&2
      printf '%s\n' "$body" | sed 1d >&2
      status=1
      continue
    fi
  fi
  printf '%s\n' "$body" > "$dst"
  chmod +x "$dst"
  echo "installed $dst"
done
exit $status
