#!/usr/bin/env bash
# Verify: every deterministic check, in order. Work is done only when this passes.
# Needs: uv (it installs Python 3.12 if missing), Node 22.22+ (or 24.15+), Docker running (Testcontainers).
set -euo pipefail
cd "$(dirname "$0")"

echo "== backend: install, format check, lint, unit and integration tests"
(cd backend && uv sync --locked && uv run ruff format --check . && uv run ruff check . && uv run pytest)

echo "== frontend: install, unit tests, production build"
(cd frontend && npm ci --no-audit --no-fund --loglevel=error && npx ng test --watch=false && npx ng build)

echo "== VERIFY PASSED"
