#!/usr/bin/env bash
# Worktree helper for parallel feature runs. Enforces the parallel-agent cap:
# too many concurrent toolchains/containers can take the machine down, so the
# cap is configurable per project (HARNESS_MAX_PARALLEL in settings.json env).
#   worktree.sh add <id>      create .claude/worktrees/<id> on feat/<id> off origin/main
#   worktree.sh remove <id>   remove the worktree (branch survives)
#   worktree.sh list          active worktrees
set -euo pipefail

MAX="${HARNESS_MAX_PARALLEL:-2}"
ROOT=$(git rev-parse --show-toplevel)
WT_DIR="$ROOT/.claude/worktrees"

case "${1:-}" in
  add)
    ID=${2:?usage: worktree.sh add <feature-id>}
    ACTIVE=$(($(git worktree list --porcelain | grep -c '^worktree ') - 1))
    if ((ACTIVE >= MAX)); then
      echo "REFUSED: $ACTIVE active feature worktrees >= HARNESS_MAX_PARALLEL=$MAX" >&2
      echo "Finish one first ($0 list), or raise the cap in .claude/settings.json env." >&2
      exit 1
    fi
    mkdir -p "$WT_DIR"
    WT="$WT_DIR/$ID"
    BASE=$(git rev-parse --verify --quiet origin/main || git rev-parse main)
    if git show-ref --quiet "refs/heads/feat/${ID}"; then
      git worktree add "$WT" "feat/${ID}"
    else
      git worktree add "$WT" -b "feat/${ID}" "$BASE"
    fi
    echo "$WT"
    ;;
  remove)
    ID=${2:?usage: worktree.sh remove <feature-id>}
    git worktree remove "$WT_DIR/$ID"
    ;;
  list)
    git worktree list
    ;;
  *)
    echo "usage: worktree.sh add|remove <feature-id> | list" >&2
    exit 2
    ;;
esac
