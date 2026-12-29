---
name: intent
description: Turn the developer's project plan into a reviewed technical checklist in implementation order.
---

# intent

Invoke `{{prefix}}intent` explicitly. Follow `workflow/guide.md` and read
`workflow/project.md`, `workflow/project-plan.md` and `workflow/build-plan.md`.

## Read the developer's plan

Keep the project plan in the developer's own words. Never author or edit it.
If it contains only prompts, ask the developer to describe the problem, users
and first release in that file. Offer focused questions in chat and wait.
Use their existing format. Ignore template prompts and examples. Optional
unknowns can stay open. If this is an unassessed shipped app, suggest
`{{prefix}}adopt` and stop.

Identify the smallest useful scope, user outcomes, constraints and exclusions.
Ask about one material ambiguity at a time. Give concrete counterexamples for
contradictions. Leave architecture choices for `design project`.

## Review the build plan

If the list is empty, propose a technical checklist from the project plan.
Otherwise review the developer's order and wording, including plain bullets.
Map each requirement to a feature or an explicit deferral. Show missing scope,
duplicates, dependency cycles and conflicts with completed or active work.
Resolve these with the developer before recording changes.

Use the guide's build plan format. Put prerequisites first, explain the proposed
order and identify the first ready feature. Each item should describe a small
testable behavior and the technical change that delivers it. Defer step-level
implementation to feature design. Preserve existing IDs, links and evidence.

## Agree and hand off

Show the proposed diff and wait for explicit approval. Update the checklist
in `workflow/build-plan.md` and approval, origin and state in `workflow/project.md`.
Preserve reviewed settings and engineering findings. Recheck IDs and dependency
order. Use the saved branch and merge policy. With verified Git, offer the
guide's planning baseline once, optionally after architecture. With deferred
or pending Git, report the outstanding setup and continue planning. Allow
design before the baseline. Leave application files untouched. Suggest
`{{prefix}}design project` or `{{prefix}}design feature <id>` for the first ready item
when shared decisions are settled. Stop.
