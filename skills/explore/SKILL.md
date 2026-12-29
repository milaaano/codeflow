---
name: explore
description: Investigate a repository question with the developer in a read-only discussion.
---

# explore

Invoke `{{prefix}}explore <question>` explicitly. Follow `workflow/guide.md` and read
`workflow/project.md` first.

## Investigate

Available even before initialization. Clarify the question or decision at stake.
Read relevant records, implementation, callers and tests. Trace a concrete
example. Use read-only inspection only. Do not change files, records, Git state,
dependencies or external systems, run commands with side effects, or launch
another stage.

## Discuss

Give a concise judgment grounded in paths or observations. Separate assumptions
from evidence. Explain a material trade-off, failure case or alternative and
what would change your conclusion. Ask for the developer's view. Stop with a
discussion, even if the idea is accepted. For follow-up suggest the relevant explicit stage, `{{prefix}}intent`,
`{{prefix}}design project`, `{{prefix}}plan build` or `{{prefix}}feature <id>`.
