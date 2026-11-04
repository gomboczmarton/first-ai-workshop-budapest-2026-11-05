# Engineering, not vibe coding

Presentation and hands-on material for the first AI workshop in Budapest,
November 5, 2026.

The workshop introduces basic concepts of AI-assisted software development by
building a small car-sharing service from scratch. The goal is to understand
the engineering process: clarify requirements, make domain decisions explicit,
write a specification, and build in small, explainable steps.

## Presentation

[![Opening slide: Engineering, not vibe coding](presentation/images/opening-slide.png)](presentation/matt-pocock-skills.html)

Open [the self-contained slide deck](presentation/matt-pocock-skills.html)
locally in a browser. GitHub displays the HTML source rather than running the
presentation.

## Starting specification

The workshop starts with deliberately short
[car-sharing requirements](requirements/car-sharing.md). The embedded version
below is a snapshot of that starting document, not a finalized specification;
the linked file is the source of truth.

<details open>
<summary>Car sharing: starting requirements</summary>

> A training example in the style of a city car-sharing service such as MOL Limo.
> These are not MOL Limo's real requirements or rules.
> This is the starting document for `/grill-with-docs`. It is short on purpose:
> the grilling finds the details.

We want a simple car-sharing app for one city. A driver can:

1. See the available cars on a map, with their fuel or battery level.
2. Reserve a car for a short time, free of charge.
3. Unlock the car when standing next to it.
4. Drive, and park on the way without ending the rental.
5. End the rental only inside the service area.
6. Pay by the minute, and see a receipt at the end.

**Not now:** registration and ID checks, real payments, real maps and GPS.

**Technology:** one self-contained HTML file. The starting requirements reference
an architectural decision record that has not yet been added to this repository.

</details>

## Workshop workflow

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
