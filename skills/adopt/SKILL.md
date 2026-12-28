---
name: adopt
description: Survey a working repository and agree on an evidence-backed baseline.
---

# adopt

Invoke `{{prefix}}adopt` explicitly. Follow `workflow/guide.md` and read
`workflow/project.md` first.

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
priorities. Resolve mismatches and agree on an ordered roadmap. Keep shipped
behavior separate from proposed changes.

After explicit review and approval, populate the project record. Give baseline
capabilities stable existing IDs and evidence, future items planned IDs and
dependencies. Record confirmed architecture, checks, prerequisites, uncertainties
and approval. Preserve all local instructions, established history and code.
Verify the record against the survey. Confirm Git defaults and offer a scoped
baseline per the guide. Suggest `{{prefix}}design project` or Feature Design.
