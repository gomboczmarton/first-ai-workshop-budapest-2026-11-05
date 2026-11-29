---
name: set-stack
description: "Record one developer's stack after cloning: write a '## Stack' section into AGENTS.md (or .github/copilot-instructions.md if the repo uses that), add stack-specific rules to CODING_STANDARDS.md, and fill in the project commands of the verify skill. Run once, right after cloning."
disable-model-invocation: true
---

# Set stack

Every developer clones this workshop repo and builds the car-sharing service in the stack they know. This skill records that stack in three places, so every later skill (`implement`, `tdd`, `verify`, `code-review`, `pr`) builds, tests and verifies the same way:

| File | What it gets |
|---|---|
| `AGENTS.md` (or `.github/copilot-instructions.md`) | A `## Stack` section: layout, commands, the verify command |
| `CODING_STANDARDS.md` | Stack-specific judgement calls, added to the general ones |
| `.github/skills/verify/SKILL.md` | Its `## This project` section: build, start and verify commands |

It writes instructions only. It does not scaffold application code: the first vertical slice (the walking skeleton ticket) does that, test-first, and creates the verify command.

## Process

### 1. Explore

Read, don't assume:

- The instruction file: `AGENTS.md`, or `.github/copilot-instructions.md` if the repo uses that one instead. Prefer `AGENTS.md`; never create the second one. If a `## Stack` section is already there, show it and ask whether to change it or stop.
- `CODING_STANDARDS.md` and `.github/skills/verify/SKILL.md`.
- `requirements/car-sharing.md`, so you know what will be built.
- Which tools are installed. Run the version commands for the toolchains you are about to offer (for example `java -version`, `node -v`, `python3 --version`, `docker info` for Testcontainers). Report what is missing or too old; never install anything.
- Whether code already exists (`backend/`, `frontend/`, `pom.xml`, `package.json`). If it does, record what is there instead of the preset.

### 2. Ask, one question at a time

Lead each question with your recommendation, so the user can accept it in a word.

**Q1. Role.** Backend, frontend, full stack, mobile (iOS) or other (for example C++)?

**Q2. Stack.** Offer the presets that fit the role, plus "other: describe it".

| Preset | Build and unit tests | Integration tests | Needs |
|---|---|---|---|
| Java · Spring Boot | Java 21, Spring Boot 4, Maven wrapper (`./mvnw`), JUnit 5 | Testcontainers (PostgreSQL), Flyway migrations | JDK 21, Docker |
| Node.js · NestJS | TypeScript, NestJS, npm, Jest | Testcontainers (PostgreSQL) | Node 22+, Docker |
| Python · FastAPI | Python 3.12, FastAPI, uv, pytest | testcontainers-python (PostgreSQL) | Python 3.12, Docker |
| Angular | Angular CLI defaults (Vitest), standalone components | Playwright for one end-to-end check (optional) | Node 22.22+ or 24.15+ |
| iOS · Swift | SwiftUI, Xcode, XCTest | a mock API in the test target | macOS, Xcode |
| C++ | CMake, GoogleTest | none: the slice is a library with a small CLI | CMake, a C++20 compiler |

- **Full stack:** one backend preset plus Angular.
- **Backend only:** the API is the product; it is checked through HTTP-level tests.
- **Frontend or mobile only:** the backend is a mock or fake API with seed data. Record where it lives.
- **C++:** propose building the pricing and trip rules (receipt, per-minute billing) as a library with tests.

**Q3. Layout.** Propose `backend/` and `frontend/` (or `app/` for a single project) at the repo root, and the local ports (for example backend `8080`, frontend `4200` with a proxy for `/api`). Accept the user's change.

**Q4. The verify command.** Propose ONE command that runs every deterministic check in order: format or lint, compile or type check, unit tests, integration tests, and the frontend build. For example `./verify.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail
(cd backend && ./mvnw -B verify)
(cd frontend && npm ci && npx ng test --watch=false && npx ng build)
```

If it doesn't exist yet, the walking skeleton ticket creates it.

### 3. Confirm, then write

Show drafts of all three changes and let the user edit them. Then write them. Don't commit: the user does.

**The `## Stack` section** of the instruction file, short and factual, in the file's existing style:

```markdown
## Stack

Role: <role>. Recorded by `/set-stack`.

- `backend/`: <framework, language, version>, port <port>
- `frontend/`: <framework, version>, port <port>, proxies `/api` to the backend

| What | Command |
|---|---|
| Run the backend | ... |
| Run the frontend | ... |
| Unit tests | ... |
| Integration tests | ... (needs Docker) |
| **Verify (all deterministic checks)** | `./verify.sh` |

Tests: unit tests next to the code, no I/O; integration tests against a real
database in a container; test through public interfaces (HTTP endpoints,
component inputs and outputs). Work is done only when `/verify` passes. Read
`CODING_STANDARDS.md` before writing code.
```

**`CODING_STANDARDS.md`**: keep the existing general rules and add a section for the stack: at most eight judgement calls that `code-review` can check. Mechanical rules (formatting, banned APIs, import shapes) belong in a linter or a test: list them under "Checks to add" instead. Starting points:

- **Spring Boot:** constructor injection only; controllers translate HTTP and delegate, no business logic; records for request and response DTOs; one Flyway migration per schema change, never edit an applied one; transactions on the service layer; integration tests use Testcontainers, not an in-memory database.
- **NestJS:** one module per domain area; DTOs validated with class-validator; services hold the logic, controllers stay thin.
- **FastAPI:** Pydantic models for request and response; dependency injection for the database session; routers thin, logic in services.
- **Angular:** standalone components; no logic in templates; data access in services; signals for component state; one feature folder per screen.
- **iOS:** views stay dumb; logic in view models; the API behind a protocol so tests can fake it.
- **C++:** RAII, no raw `new`/`delete`; pure functions for pricing rules; one test file per module.

**The `## This project` section** of `.github/skills/verify/SKILL.md`. Replace only that section:

```markdown
## This project

Recorded by `/set-stack`. Prerequisites: <JDK 21, Node 22.22+, Docker running>.

| What | Command |
|---|---|
| **Verify (the definition of done)** | `./verify.sh` |
| Backend only | `cd backend && ./mvnw -B verify` |
| Frontend only | `cd frontend && npx ng test --watch=false && npx ng build` |
| Start the backend | `cd backend && ./mvnw spring-boot:run` (port 8080) |
| Start the frontend | `cd frontend && npx ng serve` (port 4200, proxies /api) |

Integration tests start PostgreSQL with Testcontainers: Docker must be running.
```

### 4. Done

Tell the user what was written and that the next step is `/grill-with-docs requirements/car-sharing.md`. Its tickets should start with a walking skeleton: one thin vertical slice through UI, API, database and tests that also creates the verify command, if it doesn't exist yet.
