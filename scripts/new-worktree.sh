#!/usr/bin/env bash
# Create a worktree for one brief/agent: its own branch and folder.
# Usage: new-worktree.sh <branch> [--base <ref>] [--root <dir>]
# Default root: ~/Projects/ai-worktrees/<repo>  (never next to a repo that has secrets beside it)
# Handles git-crypt repos (links the key before checkout).
set -euo pipefail
branch=${1:?usage: new-worktree.sh <branch> [--base <ref>] [--root <dir>]}; shift
base=""; root=""
while [ $# -gt 0 ]; do
  case "$1" in
    --base) base=$2; shift 2 ;;
    --root) root=$2; shift 2 ;;
    *) echo "unknown option $1" >&2; exit 2 ;;
  esac
done
repo=$(git rev-parse --show-toplevel)
name=$(basename "$repo")
root=${root:-$HOME/Projects/ai-worktrees/$name}
dir="$root/${branch//\//-}"
base=${base:-$(git -C "$repo" symbolic-ref --short HEAD)}
common=$(cd "$repo" && git rev-parse --git-common-dir); common=$(cd "$repo" && cd "$common" && pwd)
mkdir -p "$root"
if [ -d "$common/git-crypt" ]; then
  git -C "$repo" worktree add --no-checkout -b "$branch" "$dir" "$base"
  wt=$(basename "$(git -C "$dir" rev-parse --git-dir)")
  ln -s "$common/git-crypt" "$common/worktrees/$wt/git-crypt"
  git -C "$dir" reset --hard -q
  echo "git-crypt key linked into the worktree"
else
  git -C "$repo" worktree add -b "$branch" "$dir" "$base"
fi
echo "worktree: $dir  (branch $branch from $base)"
missing=$(cd "$repo" && for f in .env .env.* *.local; do [ -f "$f" ] && [ ! -e "$dir/$f" ] && echo "$f"; done 2>/dev/null || true)
[ -n "$missing" ] && echo "gitignored files the worktree lacks (copy only if needed): $missing"
echo "remove later with: git worktree remove \"$dir\""
