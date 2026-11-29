#!/usr/bin/env bash
# Verify: every deterministic check, in order. Work is done only when this passes.
# Needs: JDK 21, Node 22.22+ (or 24.15+), Docker running (Testcontainers).
set -euo pipefail
cd "$(dirname "$0")"

echo "== backend: compile, unit and integration tests"
(cd backend && ./mvnw -B -q verify)

echo "== frontend: install, unit tests, production build"
(cd frontend && npm ci --no-audit --no-fund --loglevel=error && npx ng test --watch=false && npx ng build)

echo "== VERIFY PASSED"
