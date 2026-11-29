---
name: set-stack
description: "Record one developer's stack in the repo's instruction file (AGENTS.md, or .github/copilot-instructions.md if the repo uses that): how to build, run, test and verify. Also starts CODING_STANDARDS.md. Run once, right after cloning."
disable-model-invocation: true
---

# Set stack

Every developer clones this workshop repo and builds the car-sharing service in the stack they know. This skill records that stack so every later skill (`implement`, `tdd`, `code-review`, `pr`) builds, tests and verifies the same way.

It writes instructions only. It does not scaffold application code: the first vertical slice (the walking skeleton ticket) does that, test-first.

## Process

### 1. Explore

Read, don't assume:

- The instruction file: `AGENTS.md`, or `.github/copilot-instructions.md` if the repo uses that one instead. Write the stack into whichever exists (prefer `AGENTS.md`; never create the second one). If a `## Stack` section is already there, show it and ask whether to change it or stop.
- `CODING_STANDARDS.md` if it exists.
- `requirements/car-sharing.md`, so you know what will be built.
- Which tools are installed. Run the version commands for the toolchains you are about to offer (for example `java -version`, `mvn -v`, `node -v`, `python3 --version`, `docker info` for Testcontainers). Report what is missing; never install anything.

### 2. Ask, one question at a time

Lead each question with your recommendation, so the user can accept it in a word.

**Q1. Role.** Backend, frontend, full stack, mobile (iOS) or other (for example C++)?

**Q2. Stack.** Offer the presets that fit the role, plus "other: describe it".

| Preset | Build and test | Integration tests |
|---|---|---|
| Java · Spring Boot | Java 21, Spring Boot 3, Maven, JUnit 5 | Testcontainers (PostgreSQL) |
| Node.js · NestJS | TypeScript, NestJS, npm, Jest | Testcontainers (PostgreSQL) |
| Python · FastAPI | Python 3.12, FastAPI, uv or pip, pytest | testcontainers-python (PostgreSQL) |
| Angular | Angular CLI defaults and its default test runner | Playwright for one end-to-end check (optional) |
| iOS · Swift | SwiftUI, Xcode, XCTest | a mock API in the test target |
| C++ | CMake, GoogleTest | none: the slice is a library with a small CLI |

- **Full stack:** one backend preset plus Angular.
- **Backend only:** the API is the product; it is checked through HTTP-level tests.
- **Frontend or mobile only:** the backend is a mock or fake API with seed data. Record where it lives.
- **C++:** propose building the pricing and trip rules (receipt, per-minute billing) as a library with tests.

**Q3. Layout.** Propose `backend/` and `frontend/` (or `app/` for a single project) at the repo root. Accept the user's change.

**Q4. The verify command.** Propose ONE command that runs every deterministic check in order: format or lint, compile or type check, unit tests, integration tests. For example `./verify.sh`, which calls `mvn -B verify` and `npm --prefix frontend run lint && npm --prefix frontend test -- --watch=false`. It does not exist yet: the walking skeleton ticket creates it.

### 3. Confirm, then write

Show drafts of the two changes below and let the user edit them. Then write them. Don't commit: the user does.

**The `## Stack` section** of `AGENTS.md` (or `.github/copilot-instructions.md`), short and factual, in the file's existing style:

```markdown
## Stack

Role: <role>. Recorded by `/set-stack`.

- `backend/`: <framework, language, version>
- `frontend/`: <framework, version>

| What | Command |
|---|---|
| Install | ... |
| Run locally | ... |
| Unit tests | ... |
| Integration tests | ... (needs Docker for Testcontainers) |
| Lint / format | ... |
| **Verify (all deterministic checks)** | `./verify.sh` |

Tests: unit tests next to the code, no I/O; integration tests against a real
database in a container; test through public interfaces. Work is done only when
the verify command passes. Read `CODING_STANDARDS.md` before writing code.
Not yet in place: <what the walking skeleton ticket must create>.
```

**`CODING_STANDARDS.md`**, a starter of at most ten rules that are judgement calls for this stack (`code-review` reads it). For example: small functions with one job; names from `GLOSSARY.md`; no business logic in controllers or components; tests describe behaviour. Mechanical rules (formatting, banned APIs, import shapes) belong in a linter or a test, not here: list them under a "Checks to add" heading instead.

### 4. Done

Tell the user what was written and that the next step is `/grill-with-docs requirements/car-sharing.md`. Its tickets should start with a walking skeleton: one thin vertical slice through UI, API, database and tests that also creates the verify command.
