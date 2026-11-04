# Issue tracker: Local Markdown

Specs and tracked work live in this repository as Markdown files. Remote accounts
and services are not required for the workshop workflow.

## Paths

- Starting requirements: `requirements/car-sharing.md`. Preserve this as the
  starting workshop input; write refined feature specs separately.
- One feature or effort per directory: `.scratch/<feature-slug>/`.
- Feature spec: `.scratch/<feature-slug>/spec.md`.
- Implementation plan, when needed: `.scratch/<feature-slug>/plan.md`.
- One ticket per file: `.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered
  from `01` in dependency order.

Create directories and artifacts when needed. Use repository-relative Markdown
links between related files.

## Tracker operations

When a skill says to publish or create an issue, write the corresponding local
file. When it says to fetch an issue, read the referenced file. Resolve ticket
numbers within their feature directory; if the feature is ambiguous, ask for
the path.

Record triage state as a `Status:` line near the top of the ticket, using
`triage-labels.md`. Record dependencies as a `Blocked by:` line referencing
ticket paths. Append comments and discussion under `## Comments`, preserving
prior entries. Record completion as `Status: resolved`; closing rejected work
retains `Status: wontfix`.

Keep research notes, questionnaires, and other written skill outputs in the
relevant feature directory using the skill's document format. A remote issue,
comment, gist, or other published artifact is replaced by its local Markdown
equivalent unless the user explicitly requests remote publishing.

## Wayfinding

- Map: `.scratch/<feature-slug>/map.md`, containing Notes, Decisions-so-far,
  and Fog.
- Child tickets use the same `issues/` directory and a `Type:` line:
  `research`, `prototype`, `grilling`, or `task`.
- A ticket is available when it is neither claimed nor resolved nor rejected,
  and every ticket listed in `Blocked by:` is resolved. Select the lowest
  numbered available ticket.
- Claim a ticket by saving `Status: claimed` before starting work.
- Resolve it by appending `## Answer`, saving `Status: resolved`, and adding
  a summary and link to the map's Decisions-so-far.
