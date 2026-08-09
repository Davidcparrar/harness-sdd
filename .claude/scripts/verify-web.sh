#!/usr/bin/env bash
# Web-stack verification, chained from verify.sh when a frontend exists.
# Paths are overridable so this script's own tests can point at fixtures
# without mutating the real frontend workspace.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../.."

FRONTEND_DIR="${FRONTEND_DIR:-frontend}"
if [[ ! -d $FRONTEND_DIR ]]; then
  echo "verify-web: no $FRONTEND_DIR/ — skipping"
  exit 0
fi
cd "$FRONTEND_DIR"

# ONE package manager, ONE entry point per check. Adjust commands to the
# project's toolchain in /project-init; do not add a second package manager.
echo "== web: lint =="
pnpm lint
echo "== web: format =="
pnpm format:check
echo "== web: types =="
pnpm typecheck
echo "== web: tests (unit + component) =="
pnpm test -- --run
echo "== web: build =="
pnpm build

echo "verify-web: ALL GREEN"
