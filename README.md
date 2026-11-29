# Engineering, not vibe coding

Presentation and hands-on material for the first AI workshop in Budapest:
part 1 on November 5, 2026, and part 2, from requirement to pull request.

The workshop introduces basic concepts of AI-assisted software development by
building a small car-sharing service from scratch. The goal is to understand
the engineering process: clarify requirements, make domain decisions explicit,
write a specification, and build in small, explainable steps.

## Presentation

[![Opening slide: Engineering, not vibe coding](presentation/images/opening-slide.png)](presentation/matt-pocock-skills.html)

Open the self-contained slide decks locally in a browser. GitHub displays the
HTML source rather than running the presentation.

- Part 1: [Engineering, not vibe coding](presentation/matt-pocock-skills.html)
- Part 2: [From requirement to pull request](presentation/ai-workshop-part-2.html)

## Starting specification

The hands-on starts from [car-sharing requirements](requirements/car-sharing.md):
twelve requirements for drivers and an operator, with acceptance criteria,
Mermaid flow diagrams and SVG mockups of the screens. The grilling sharpens
them into a spec. The first live feature is "see the
available cars", built as a walking skeleton.

## Workshop workflow

1. Clone this repository and open it in VS Code with GitHub Copilot in agent
   mode.
2. Check out your stack branch and run `./verify.sh` (Docker must be running):

   | Branch | Backend | You need |
   |---|---|---|
   | `stack/java-spring-angular` | Java 21, Spring Boot 4, Maven, Flyway | JDK 21, Docker |
   | `stack/node-nestjs-angular` | Node.js, NestJS, TypeORM | Node 22.22+, Docker |
   | `stack/python-fastapi-angular` | Python 3.12, FastAPI, uv, Alembic | uv, Docker |

   Every branch has an Angular 22 frontend, PostgreSQL with Testcontainers, and
   its stack, commands and rules in `AGENTS.md` and `CODING_STANDARDS.md`.
3. Run `/grill-with-docs requirements/car-sharing.md`, then `/to-spec`,
   `/to-tickets`, `/implement 01` in a new session, `/code-review main`, and
   `/pr`.

Use `/grill-with-docs` with `requirements/car-sharing.md` to clarify the example
and capture domain terms and decisions. The live demo asks at most 10 questions
across all rounds before offering **Quick result (Recommended)** or
**Keep grilling**. A quick result records unresolved questions and assumed
answers explicitly in the specification.

Specs, tickets, plans, and discussions stay in local Markdown files under
`.scratch/<feature>/`; GitHub Issues and other remote trackers are not required.
Domain definitions belong in `GLOSSARY.md`, and architectural decisions belong
in `docs/adr/`, created as decisions emerge.

## Skills and project settings

The repository includes [Matt Pocock's skills](https://github.com/mattpocock/skills)
in `.github/skills/`. Project-specific behavior lives in [AGENTS.md](AGENTS.md)
and its linked [configuration documents](docs/agents/), keeping the skill
definitions unchanged and upgradable.
