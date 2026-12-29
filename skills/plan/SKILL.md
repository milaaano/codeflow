---
name: plan
description: Review the developer's build order against approved requirements and architecture.
---

# plan build

Invoke `{{prefix}}plan build` explicitly. Follow `workflow/guide.md`. Check
`workflow/project.md` and verify the approved `workflow/project-plan.md` and
`workflow/architecture.md`. Route unresolved inputs to `{{prefix}}intent` or
`{{prefix}}design project`. Read the developer's `workflow/build-plan.md`.
If it has only prompts or examples, ask for their proposed order and wait.
Accept plain bullets. Use existing roadmap items as input with their agreement.

## Review the order

Map each release requirement to a small testable feature or an explicit deferral.
Compare the draft with architecture constraints and existing capabilities.
Discuss missing behavior, oversized items, duplicates, unknown dependencies,
cycles and order conflicts one at a time. Explain the impact and let the
developer decide. Separate setup and prototypes from product features.
Leave step-level work for feature design.

Use one line per feature under Features. Preserve stable lowercase hyphenated
IDs through reordering, including existing IDs, links, states and evidence.
Allocate unused IDs only for new work. List prerequisites first, for example
`- [ ] 02-redirect — Resolve a code. Depends on 01-create-link.`
Keep adopted items checked and labeled `existing` with links to verified evidence.

For an improvement use `Improves 01-create-link.` to identify the one feature
directly changed, independent of prerequisites. Verify the parent has shipped.
Resolve ambiguity with the developer. Reject self-links, missing IDs, cycles,
duplicate relationships and conflicts with active work. Preserve the original
item. Keep the improvement planned until its own design starts.

## Approve the build plan

Show the proposed checklist, dependencies, rationale and first ready ID.
Use the guide's approval and save procedure for `workflow/build-plan.md`
and `workflow/history.md`. Recheck references and order. Keep progress edits
out of planning history. If a feature was interrupted, return to its ID.
Otherwise suggest `{{prefix}}feature <id>` for the first ready item or
`{{prefix}}workflow-status` if none is ready. Stop.
