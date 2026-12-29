---
name: intent
description: Clarify the developer's product plan and record approval of the first release or a revision.
---

# intent

Invoke `{{prefix}}intent` explicitly. Follow `workflow/guide.md` and read
`workflow/project.md` and `workflow/project-plan.md`. For an unassessed
established application suggest `{{prefix}}adopt` and stop.

## Clarify scope

Only the developer writes this document. Respect their format and linked
requirements. If blank or only prompts, ask them to draft the problem, users
and first release in the file and wait. Reuse answers already present.

Identify user outcomes, constraints, exclusions and the smallest useful
release. For each material gap or contradiction, first explain in one sentence
why it matters, then ask one focused question and wait. For example, “Account
requirements affect who can try the product. Who can create a link?” Let the
developer update the document. Re-read it to verify agreed points. Leave
system design and implementation order for the following stages.

## Approve the product plan

Follow Checking approval and Saving an approved plan in the guide. Review the
final developer-written text and exclusions. Record approval of this document
alone in `workflow/project.md` and `workflow/history.md`. Preserve origin
`adopt` if present, otherwise use `intent`. Identify any affected architecture,
features and build order. For the first release invite the developer to draft
`workflow/architecture.md` and suggest `{{prefix}}design project`. For revisions
suggest the first affected stage or return to the interrupted feature. Stop.
