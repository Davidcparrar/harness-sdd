#!/usr/bin/env bash
# Doc word ceilings (anti-bloat, Philosophy #3/#4). Two modes:
#   (no args)  sweep every governed doc — used by verify.sh and the gates
#   --hook     read a PostToolUse JSON payload on stdin and check ONLY the
#              file just written; exit 2 (blocking) with an instructive
#              message so the writing agent gets feedback BEFORE review,
#              not after it already busted the ceiling.
# Anchored to the repo root via BASH_SOURCE, not cwd: the globs below are
# relative, so running from anywhere else used to match nothing and exit 0 —
# a silent pass that reported a busted budget as green.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../.."

WARN_PCT=80

budget_for() { # path -> max words ('' = not a governed doc)
  case "$1" in
    docs/constitution.md) echo 800 ;;
    docs/project.md | docs/architecture/overview.md) echo 400 ;;
    docs/architecture/modules/*.md) echo 400 ;;
    docs/use-cases/UC-*.md) echo 200 ;;
    docs/adr/*.md) echo 200 ;;
    features/*/spec.md | features/archive/*/spec.md) echo 800 ;;
    features/*/spike/findings.md | features/archive/*/spike/findings.md) echo 400 ;;
    *) echo "" ;;
  esac
}

check_file() { # path -> 0 ok, 1 over budget
  local f=$1 max words
  max=$(budget_for "$f")
  [[ -z $max || ! -f $f ]] && return 0
  words=$(wc -w <"$f")
  if ((words > max)); then
    echo "OVER BUDGET: $f ($words words > $max). Cut $((words - max)) words —" \
      "criteria and evidence must survive; drop restatement and prose." >&2
    return 1
  elif ((words * 100 >= max * WARN_PCT)); then
    echo "warning: $f at $((words * 100 / max))% of budget ($words/$max words)"
  fi
  return 0
}

if [[ ${1:-} == --hook ]]; then
  file=$(python3 -c 'import json,sys
print(json.load(sys.stdin).get("tool_input", {}).get("file_path", ""))' 2>/dev/null || true)
  [[ -z $file ]] && exit 0
  check_file "${file#"$PWD/"}" || exit 2
  exit 0
fi

fail=0 checked=0
# Archived features are globbed explicitly: features/*/ stops matching once a
# feature moves to features/archive/, so those budgets silently went unchecked
# — the same "green because it never ran" trap the cd above guards against.
for f in docs/constitution.md docs/project.md docs/architecture/overview.md \
  docs/architecture/modules/*.md docs/use-cases/UC-*.md docs/adr/*.md \
  features/*/spec.md features/archive/*/spec.md \
  features/*/spike/findings.md features/archive/*/spike/findings.md; do
  [[ -f $f ]] || continue
  checked=$((checked + 1))
  check_file "$f" || fail=1
done

if ((checked == 0)); then
  echo "ERROR: doc budget check evaluated 0 files — a run that evaluated" \
    "nothing is a broken check, not a clean bill of health." >&2
  exit 1
fi
exit $fail
