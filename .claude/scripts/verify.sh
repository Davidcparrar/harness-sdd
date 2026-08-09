#!/usr/bin/env bash
# Single verification entry point (Python overlay). All gates run this;
# the reviewer reruns it independently and never approves on red.
set -euo pipefail
cd "$(git rev-parse --show-toplevel 2>/dev/null || pwd)"

echo "== tests =="
uv run pytest tests -q

echo "== lint =="
uv run ruff check src tests
uv run ruff format --check src tests

echo "== types =="
uv run ty check src

echo "== test-import rule (__all__ surface) =="
uv run .claude/scripts/check_test_imports.py

echo "== spike leakage =="
if grep -rn --include='*.py' -E 'features/.*/spike|from spike|import spike' src 2>/dev/null; then
  echo "FAIL: production code references spike artifacts"
  exit 1
fi

echo "== doc budgets =="
bash .claude/scripts/check_doc_budget.sh

# Second-stack verifies chain here so the gate stays "one command, all green"
if [[ -x .claude/scripts/verify-web.sh ]]; then
  bash .claude/scripts/verify-web.sh
fi

echo "verify: ALL GREEN"
