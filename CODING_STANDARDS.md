# Coding standards

Judgement calls that `code-review` checks on every change. Mechanical rules
(formatting, banned APIs, import shapes) belong in a linter or a test, not here:
list them under "Checks to add" until they are automated.

## General

1. Small functions with one job; a name that says what, not how.
2. Domain names come from `GLOSSARY.md`; don't invent synonyms for its terms.
3. Business rules live in one place, not in controllers, components or templates.
4. Tests describe behaviour through public interfaces (HTTP endpoints, component
   inputs and outputs), not private functions.
5. No dead code, no commented-out code, no unexplained TODOs.
6. One ticket, one change: no drive-by refactors in the same commit.

## Stack: FastAPI

1. Pydantic models for request and response bodies; validate at the boundary.
2. Routers stay thin; business rules live in plain functions or services.
3. Dependencies (`Depends`, in the `Annotated` form) for the database and
   anything a test needs to replace.
4. The schema changes only through Alembic migrations.
5. Type hints everywhere; integration tests use Testcontainers (PostgreSQL),
   not SQLite.

## Stack: Angular

1. Standalone components; signals for component state.
2. No business logic in templates; data access in services.
3. One feature folder per screen; components stay small.
4. Tests check what the user sees (text, buttons, inputs), not internals.

## Checks to add

_Mechanical rules waiting for a linter rule, a test or a pre-commit hook._
