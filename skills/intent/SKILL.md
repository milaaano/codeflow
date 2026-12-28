---
name: intent
description: Define a new project's purpose and ordered roadmap with the developer.
---

# intent

Invoke `{{prefix}}intent` explicitly. Follow `workflow/guide.md` and read
`workflow/project.md` first.

## Discover

Check repository state and existing plans. If a shipped product already exists,
suggest `{{prefix}}adopt`. If context is approved, summarize it and ask what
should change before revising it. Preserve decisions, IDs and completed history.

Ask for the developer's product proposal first. Focus each turn on one material
gap. Establish who has the problem, what successful use looks like, minimum
scope, exclusions, dependencies, constraints and how to measure success. Challenge
contradictions with concrete examples. Defer architecture to Project Design.

## Agree and hand off

Show a short proposed project record and priority-ordered, dependency-consistent
roadmap of observable outcomes with stable IDs. Clearly flag unresolved assumptions.
Wait for explicit approval before editing. Update the project template in place,
record approval and mark new items planned. Verify IDs and dependencies. Confirm
the Git defaults and offer the reviewed baseline from the guide, optionally after
architecture. Leave application files untouched. Suggest `{{prefix}}design project`
or `{{prefix}}design feature <id>` when shared decisions are already settled.
