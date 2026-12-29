---
name: adopt
description: Survey a working repository and agree on an evidence-backed baseline.
---

# adopt

Invoke `{{prefix}}adopt` explicitly. Follow `workflow/guide.md` and read
`workflow/project.md`, the developer's `workflow/project-plan.md` and
`workflow/build-plan.md` first.

## Survey without changing files

Review existing guidance and project records, working tree, manifests, lockfiles,
entry points, interfaces, data model, CI and representative tests. Trace actual
behavior through relevant paths. Identify build, test and lint commands from
the repository. Distinguish observed results, code-based inferences and unverified
historical claims. Do not run mutating setup or touch secrets. If the project
is empty, suggest `{{prefix}}intent`.

## Discuss and record

Show concise capabilities with file references, conventions, gaps and risks.
Ask for the developer's account of users, intent, constraints and future
priorities. Reuse their written requirements. For missing product direction,
ask the developer to fill in their project plan. Never write it for them.
Resolve mismatches and propose a technical checklist in implementation order.

After explicit review and approval, update `workflow/build-plan.md` using the
guide's format. Link checked `existing` capabilities to baseline evidence.
Give future items stable IDs and dependencies. Record observed behavior,
architecture, checks, prerequisites, uncertainties and approval in
`workflow/project.md`. Preserve local instructions, established history and code.
Verify the record against the survey. Confirm Git defaults and offer a scoped
baseline per the guide. Suggest `{{prefix}}design project` or `design feature`.
