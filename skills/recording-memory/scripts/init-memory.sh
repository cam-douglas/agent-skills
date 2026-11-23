#!/bin/sh
# Creates the agent state and memory folders. Never overwrites an existing file.
#   sh init-memory.sh            <repo>/.agents/STATE.md and <repo>/.agents/memory/
#   sh init-memory.sh --machine  ~/.agents/memory/
set -eu
ASSETS="$(CDPATH= cd -- "$(dirname -- "$0")/../assets" && pwd)"
if [ "${1:-}" = "--machine" ]; then
  BASE="$HOME/.agents"
else
  BASE="$(git rev-parse --show-toplevel 2>/dev/null || pwd)/.agents"
  if [ ! -e "$BASE/STATE.md" ]; then
    mkdir -p "$BASE"
    cp "$ASSETS/STATE.md" "$BASE/STATE.md"
    echo "created $BASE/STATE.md"
  fi
fi
for dir in memories blockers blockers-fixed runbooks; do
  if [ ! -d "$BASE/memory/$dir" ]; then
    mkdir -p "$BASE/memory/$dir"
    : > "$BASE/memory/$dir/.gitkeep"
    echo "created $BASE/memory/$dir/"
  fi
done
if [ ! -e "$BASE/memory/MEMORY.md" ]; then
  cp "$ASSETS/MEMORY.md" "$BASE/memory/MEMORY.md"
  echo "created $BASE/memory/MEMORY.md"
fi
# Lessons for the skill pack are collected once per machine, from every project.
if [ "${1:-}" = "--machine" ] && [ ! -e "$BASE/memory/LESSONS.md" ]; then
  cp "$ASSETS/LESSONS.md" "$BASE/memory/LESSONS.md"
  echo "created $BASE/memory/LESSONS.md"
fi
