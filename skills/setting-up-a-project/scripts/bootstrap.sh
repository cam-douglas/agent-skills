#!/bin/sh
# Sets up the current repository for agents. Creates only what's missing and never overwrites a file.
#   sh bootstrap.sh                     show what it would create (dry run)
#   sh bootstrap.sh --apply             create it
#   sh bootstrap.sh --apply --cursor    also add .cursorignore
set -eu

HERE="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)" # this skill's folder
SKILLS="$(dirname "$HERE")"
PACK_SKILLS="$(dirname "$(CDPATH= cd -- "$HERE" && pwd -P)")" # the pack's own skills/, where stack skills live
ROOT="$(git rev-parse --show-toplevel 2>/dev/null || pwd)"
APPLY=0
CURSOR=0
for arg in "$@"; do
  case "$arg" in
    --apply) APPLY=1 ;;
    --cursor) CURSOR=1 ;;
    *) echo "usage: sh bootstrap.sh [--apply] [--cursor]" >&2; exit 2 ;;
  esac
done

say() {
  if [ "$APPLY" = 1 ]; then echo "created   $1"; else echo "would add $1"; fi
}

copy_new() { # copy_new <path in repo> <template>
  if [ -e "$ROOT/$1" ]; then return 0; fi
  say "$1"
  if [ "$APPLY" = 1 ]; then
    mkdir -p "$(dirname "$ROOT/$1")"
    cp "$2" "$ROOT/$1"
  fi
}

# Always-on instructions: the project file, plus the pointer Claude Code reads.
copy_new AGENTS.md "$HERE/assets/project-agents.md"
if [ ! -e "$ROOT/CLAUDE.md" ]; then
  say "CLAUDE.md (one line: @AGENTS.md)"
  if [ "$APPLY" = 1 ]; then printf '@AGENTS.md\n' > "$ROOT/CLAUDE.md"; fi
fi

# Project docs: an index now; each folder is created when something is first written to it.
copy_new docs/README.md "$HERE/assets/docs-readme.md"

# Working state and memory. This skill creates them. recording-memory only updates them.
for pair in \
  .cursor/STATE.md:cursor-STATE.md \
  .cursor/MEMORY.md:cursor-MEMORY.md \
  .cursor/BLOCKERS.md:cursor-BLOCKERS.md \
  .cursor/DECISIONS.md:cursor-DECISIONS.md \
  .cursor/LESSONS.md:cursor-LESSONS.md \
  .cursor/PROJECT.md:cursor-PROJECT.md
do
  copy_new "${pair%%:*}" "$HERE/assets/${pair#*:}"
done
for dir in .cursor/memories .cursor/task .cursor/handover .cursor/handover/used; do
  if [ ! -d "$ROOT/$dir" ]; then
    say "$dir/"
    if [ "$APPLY" = 1 ]; then mkdir -p "$ROOT/$dir"; fi
  fi
done

# Keep secret files out of git.
missing=""
for pattern in '.env' '.env.*' '!.env.example' '*.pem' '*.key' '*.p12' '*.pfx' 'credentials.json' 'secrets.json'; do
  if ! grep -qxF -- "$pattern" "$ROOT/.gitignore" 2>/dev/null; then
    missing="$missing
$pattern"
  fi
done
if [ -n "$missing" ]; then
  say ".gitignore entries:$(printf '%s' "$missing" | tr '\n' ' ')"
  if [ "$APPLY" = 1 ]; then printf '\n# Secret files%s\n' "$missing" >> "$ROOT/.gitignore"; fi
fi

if [ "$CURSOR" = 1 ]; then copy_new .cursorignore "$HERE/assets/cursorignore"; fi

# Stack skills: link each project-scoped pack skill whose detect paths match this repo.
exclude() { # keep a link to this machine's pack out of commits
  file="$(git -C "$ROOT" rev-parse --path-format=absolute --git-path info/exclude 2>/dev/null)" || return 0
  mkdir -p "$(dirname "$file")"
  grep -qxF -- "$1" "$file" 2>/dev/null || printf '%s\n' "$1" >> "$file"
}
link_new() { # link_new <path in repo> <target> <why>
  if [ -e "$ROOT/$1" ] || [ -L "$ROOT/$1" ]; then return 0; fi
  say "$1 -> $2 ($3)"
  if [ "$APPLY" = 1 ]; then
    mkdir -p "$(dirname "$ROOT/$1")"
    ln -s "$2" "$ROOT/$1"
    exclude "$1"
  fi
}
for skill in "$PACK_SKILLS"/*/SKILL.md; do
  front=$(sed -n '2,/^---$/p' "$skill")
  printf '%s\n' "$front" | grep -Eq '^[[:space:]]+scope:[[:space:]]*["'\'']?project["'\'']?[[:space:]]*$' || continue
  found=""
  for probe in $(printf '%s\n' "$front" | sed -n 's/^[[:space:]]*detect:[[:space:]]*//p' | tr -d "\"'"); do
    case "$probe" in
      *:*) grep -qF -- "${probe#*:}" "$ROOT/${probe%%:*}" 2>/dev/null && found=$probe ;;
      *) if [ -e "$ROOT/$probe" ]; then found=$probe; fi ;;
    esac
    if [ -n "$found" ]; then break; fi
  done
  if [ -z "$found" ]; then continue; fi
  name=$(basename "$(dirname "$skill")")
  if [ -e "$HOME/.agents/skills/$name" ]; then continue; fi # global on this machine already; a repo link would list it twice
  link_new ".agents/skills/$name" "$(dirname "$skill")" "found $found"
  # Claude Code reads .claude/skills/, not .agents/skills/.
  if [ ! -e "$ROOT/.claude/skills" ] && [ ! -L "$ROOT/.claude/skills" ]; then
    if [ -z "${claude_dir:-}" ]; then link_new .claude/skills ../.agents/skills "so Claude Code sees them"; fi
    claude_dir=1
  elif [ ! -L "$ROOT/.claude/skills" ]; then
    link_new ".claude/skills/$name" "$(dirname "$skill")" "found $found"
  fi
done

# Git safety hooks, from enforcing-rules-in-code.
if git -C "$ROOT" rev-parse --git-dir >/dev/null 2>&1; then
  HOOKS_DIR="$(git -C "$ROOT" rev-parse --path-format=absolute --git-path hooks)"
  if ! grep -q git-guard "$HOOKS_DIR/pre-commit" 2>/dev/null; then
    if [ "$APPLY" = 1 ]; then
      (cd "$ROOT" && sh "$SKILLS/enforcing-rules-in-code/scripts/install-git-hooks.sh") ||
        echo "note      an existing git hook was kept; merge it by hand as described above"
    else
      say "git hooks: pre-commit, commit-msg, pre-push"
    fi
  fi
else
  echo "note      not a git repository, so no git hooks were installed"
fi

if [ "$APPLY" = 1 ]; then
  echo "Done. Fill in AGENTS.md with this repo's real commands (writing-agents-md)."
else
  echo "Dry run: nothing was changed. Run again with --apply to create these."
fi
