#!/usr/bin/env bash
# Save your progress (run at "end session"):   school/tools/save.sh "message"
#
# Commits TWO repos that share this folder:
#   1. the school  (.git)       → public: AGENTS.md, school/, tool wrappers, book catalogues
#   2. your data   (.git-data)  → PRIVATE: student/, feedback/, exams/, subjects/, diagnostic/, scratch/, progress.md
# student/registration.md (your email) is never committed to either.
# Each repo is pushed only if it has an "origin" remote.
set -euo pipefail
cd "$(dirname "$0")/../.."
msg="${1:-session $(date +%F)}"
DATA=(git --git-dir=.git-data --work-tree=.)

if [ ! -d .git-data ]; then
  git init -q --bare -b main .git-data
  "${DATA[@]}" config status.showUntrackedFiles no
  echo "created private data repo: .git-data"
fi

paths=()
for p in student feedback exams subjects diagnostic scratch progress.md; do [ -e "$p" ] && paths+=("$p"); done
"${DATA[@]}" add -f -A -- "${paths[@]}" ':!:student/registration.md' ':!:**/.DS_Store'

git add -A
for repo in school data; do
  if [ "$repo" = school ]; then G=(git); else G=("${DATA[@]}"); fi
  if "${G[@]}" diff --cached --quiet 2>/dev/null && "${G[@]}" rev-parse -q --verify HEAD >/dev/null; then
    echo "$repo: nothing to commit"
  else
    "${G[@]}" commit -q -m "$msg" && echo "$repo: committed"
  fi
  if "${G[@]}" remote get-url origin >/dev/null 2>&1; then
    "${G[@]}" push -q -u origin main && echo "$repo: pushed"
  fi
done
