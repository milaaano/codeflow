---
name: design
description: Review a developer's architecture draft and agree on shared system decisions.
---

# design project

Invoke `{{prefix}}design project` explicitly. For an old feature invocation,
point to `{{prefix}}feature <id>` and stop. Follow `workflow/guide.md` and
read `workflow/project.md`, the approved `workflow/project-plan.md` and
`workflow/architecture.md`. Resolve outstanding product scope in `{{prefix}}intent`.
For older projects offer to bring forward the developer's existing decisions.
If only worksheet prompts exist, ask for their initial design in the file
and wait. A short outline is sufficient for a small project.

## Discuss the design

Trace a representative user action across components. Discuss relevant
boundaries, data ownership, interfaces, failure cases, technologies, deployment
and constraints. Use actual project evidence. Ask for the developer's approach
first wherever it is missing. Address one consequential decision at a time.
Explain what works and the strongest concrete drawback. Defend an alternative
when warranted. Invite a challenge and wait. Reuse settled choices.

## Approve the architecture

Show the proposed design, reasons, alternatives and affected contracts. Use
the guide's approval and save procedure for `workflow/architecture.md`.
Record this version in `workflow/history.md`. Preserve existing decision IDs
and rationale. Flag affected work, evidence or dependencies for review in
`workflow/project.md`. A first design needs only the approved product plan.
Invite the developer to draft `workflow/build-plan.md`, then suggest
`{{prefix}}plan build`. For revisions return to the interrupted feature when
its plans are current. Stop.
