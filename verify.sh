#!/usr/bin/env bash
# Verify: every deterministic check, in order. Work is done only when this passes.
# Needs: Node 22.22+ (or 24.15+), Docker running (Testcontainers).
set -euo pipefail
cd "$(dirname "$0")"

echo "== backend: install, lint, build, unit tests, integration tests"
(cd backend && npm ci --no-audit --no-fund --loglevel=error && npm run lint && npm run build && npm test && npm run test:e2e)

echo "== frontend: install, unit tests, production build"
(cd frontend && npm ci --no-audit --no-fund --loglevel=error && npx ng test --watch=false && npx ng build)

echo "== VERIFY PASSED"
