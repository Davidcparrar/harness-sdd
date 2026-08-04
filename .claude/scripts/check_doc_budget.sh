#!/usr/bin/env bash
# Enforce doc token ceilings (anti-bloat, Philosophy #3/#4).
# Word counts approximate tokens at ~0.75 words/token; ceilings chosen so each
# doc stays inside its budget with margin. Warn at 80%, fail over 100%.
set -euo pipefail

fail=0

check() { # path max_words label
  local path=$1 max=$2 label=$3 words
  [[ -f $path ]] || return 0
  words=$(wc -w <"$path")
  if ((words > max)); then
    echo "OVER BUDGET: $path ($words words > $max) — $label"
    fail=1
  elif ((words * 5 > max * 4)); then
    echo "warning: $path at $((words * 100 / max))% of budget ($words/$max words)"
  fi
}

check docs/constitution.md 800 "constitution <=2 pages"
check docs/project.md 400 "vision <=1 page"
check docs/architecture/overview.md 400 "module map <=1 page"

for f in docs/architecture/modules/*.md; do
  [[ -e $f ]] && check "$f" 400 "module doc <=1 page"
done
for f in docs/use-cases/UC-*.md; do
  [[ -e $f ]] && check "$f" 200 "use case <=1/2 page"
done
for f in docs/adr/*.md; do
  [[ -e $f ]] && check "$f" 200 "ADR <=1/2 page"
done
for f in features/*/spec.md; do
  [[ -e $f ]] && check "$f" 800 "spec <=2 pages (2-minute read)"
done
for f in features/*/spike/findings.md; do
  [[ -e $f ]] && check "$f" 400 "spike findings <=1 page"
done

exit $fail
