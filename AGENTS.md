# Project purpose

This repository contains presentation and workshop material for learning
AI-assisted software development. Participants build a car-sharing service from
scratch to understand basic concepts through a practical, incremental example.
Favor small, explainable steps and workshop-ready examples over production scope.

Read `requirements/car-sharing.md` before changing the car-sharing example.
Its screens are SVG mockups in `requirements/mockups/`, its flows Mermaid diagrams.
Presentation material lives in `presentation/`.

## Getting started

Each developer builds the example in their own stack, on a ready-made stack
branch: `stack/java-spring-angular`, `stack/node-nestjs-angular` or
`stack/python-fastapi-angular`. That branch records the stack, the commands and
the single verify command in a `## Stack` section here. If this file has no
`## Stack` section, you are not on a stack branch: ask the user which one to
check out before writing application code.

Skills live in `.github/skills/`. If your agent cannot run a skill by its name,
read `.github/skills/<name>/SKILL.md` and follow it.

## Implementing and verifying

When implementing (`implement`, `tdd`), run the `verify` skill after every
red→green step and before every commit. A ticket is done only when its verify
command passes. Before writing code, read `CODING_STANDARDS.md`.

## Stack

Role: full stack.

- `backend/`: Python 3.12, FastAPI, uv, SQLAlchemy 2 with PostgreSQL (psycopg),
  Alembic migrations (run on start), pytest, ruff, port 8080. API under `/api`;
  health at `/api/health`. The schema changes only through migrations in
  `backend/migrations/versions/`.
- `frontend/`: Angular 22, standalone components, Vitest, port 4200; proxies
  `/api` to the backend (`frontend/proxy.conf.json`).

| What | Command |
|---|---|
| Run the backend | `cd backend && uv run uvicorn app.main:app --port 8080 --reload` (`DATABASE_URL`; default `postgresql+psycopg://carsharing:carsharing@localhost:5432/carsharing`) |
| Run the frontend | `cd frontend && npx ng serve` |
| New migration | `cd backend && uv run alembic revision -m "..."` |
| Backend tests (unit + Testcontainers) | `cd backend && uv run pytest` |
| Frontend tests | `cd frontend && npx ng test --watch=false` |
| **Verify (all deterministic checks)** | `./verify.sh` |

Tests: unit tests in `backend/tests/`, no I/O; integration tests in
`backend/tests/integration/` against PostgreSQL in a container (Testcontainers),
never SQLite or an in-memory database; test through public interfaces (HTTP
endpoints, component inputs and outputs). Work is done only when `/verify`
passes. Read `CODING_STANDARDS.md` before writing code.

## Agent skills

### Issue tracker

Use local Markdown files for specs, tickets, plans, and work discussions.
Before creating, reading, or updating these artifacts, read
`docs/agents/issue-tracker.md`. Treat skill instructions to publish an issue or
comment as local file operations, not GitHub Issues or another remote tracker.
Use remote publishing only when the user explicitly requests it.

### Triage labels

Record triage roles locally using the vocabulary in
`docs/agents/triage-labels.md`; read it before triaging a ticket.

### Domain docs

Use a single-context domain model. Before domain exploration or design work, read
`docs/agents/domain.md` for glossary and architectural decision conventions.

### Code review

When `code-review` briefs its two reviewers, add this line to both briefs:
"Do not invoke /code-review or spawn additional agents: perform this review
directly."

### Live-demo grilling

For `grill-with-docs` and the `grilling` it invokes, ask at most 10 substantive
questions across all rounds of the same interview. Keep a cumulative count;
follow-up questions count too, and switching skills or rounds does not reset it.
This project-specific timebox replaces the upstream unlimited interview.

After the tenth answer, if questions remain, use `ask_user` to ask
"Quick result or keep grilling?" with choices `Quick result (Recommended)` and
`Keep grilling`. This checkpoint is outside the substantive-question count.
Continue beyond 10 only when the user explicitly selects `Keep grilling`.
If the interview is complete sooner, finish without padding the question count.

When the user selects `Quick result`, list every remaining open question with
the answer you will assume, then produce the local Markdown spec with those
question-answer pairs in an explicit `## Assumptions` section. Distinguish
assumptions from user-confirmed decisions; do not record them as settled glossary
definitions or ADRs. The quick-result choice authorizes drafting the spec, not
implementing it.

## Maintaining project customizations

Keep project-specific settings in this file and its linked reference documents.
Keep installed skill definitions unchanged so upstream upgrades remain possible.
When the user agrees to a durable project convention, update its authoritative
document rather than duplicating it across skills.

Use `writing-for-agents` when editing agent instructions. Keep this file focused
on project purpose and short, task-triggered pointers; put detailed conventions
in linked documents. Use `retro` for session retrospectives that identify useful
instruction changes, and revise or remove stale guidance as the project evolves.
