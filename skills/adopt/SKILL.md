---
name: adopt
description: Survey a working repository and agree on an evidence-backed baseline.
---

# adopt

Invoke `{{prefix}}adopt` explicitly. Follow `workflow/guide.md` and read
`workflow/project.md`, the developer's `workflow/project-plan.md` and the existing
`workflow/architecture.md` and `workflow/build-plan.md` drafts.

## Survey without changing files

Review existing guidance and project records, working tree, manifests, lockfiles,
entry points, interfaces, data model, CI and representative tests. Trace actual
behavior through relevant paths. Identify build, test and lint commands from
the repository. Distinguish observed results, code-based inferences and unverified
historical claims. Do not run mutating setup or touch secrets. If the project
is empty, suggest `{{prefix}}onboard` and stop.

## Discuss and record

Show concise capabilities with file references, conventions, gaps and risks.
Ask for the developer's account of users, intent, constraints and future
priorities. Reuse their written requirements. For missing product direction,
ask the developer to fill in their project plan. Never write it for them.
Resolve mismatches. Reuse the setup questions and visibility checks from
`onboard` for missing settings. Show a baseline diff and obtain explicit
approval before saving observed capabilities with evidence links, origin
`adopt`, engineering checks and settings in `workflow/project.md`. Preserve
custom guidance, working code and in-progress records. Verify against the
survey. Follow the guide's reviewed migration for older projects.

Keep the capability inventory separate from planning approval. Retain shipped
IDs and evidence for `{{prefix}}plan build`. Suggest only the first missing
or affected stage in order, `{{prefix}}intent`, `{{prefix}}design project`,
`{{prefix}}plan build`. Ask for the developer's draft where missing. If all
three are current suggest `{{prefix}}workflow-status`. Stop.
