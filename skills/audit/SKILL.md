---
name: audit
description: Inspect the feature diff and affected code, document defects and verify repairs.
---

# audit

Invoke `{{prefix}}audit` explicitly. Follow `workflow/guide.md` and read
`workflow/project.md` first.

## Inspect

Require current passing evidence for every required criterion in the active
`workflow/features/<id>.md` and the correct branch. Verify the snapshot. If
coverage or freshness is missing, send the feature back to `test`.

Read the full change from the recorded base, staged and unstaged changes,
untracked additions, tests, callers and affected dependencies. Trace real
paths against acceptance criteria. Check reachable failure cases, data loss,
authorization, input boundaries, concurrency, compatibility and test assertions
where relevant. Run focused safe reproductions. Distinguish verified defects
from speculation and pre-existing limitations. Never edit the implementation.

## Record and route

Record the review snapshot, inspected paths, checks, coverage limitations and
explicit verdict even for zero findings. Give each defect a stable ID, concrete
location, trigger and evidence, actual consequence, severity, blocking decision,
proposed remedy and disposition. Critical or high impact and broken requirements
block. Explain lesser impact. Keep unresolved IDs open across revisions. Recheck
the original trigger, fix and regression coverage before marking resolved.

Update Tests and audit and Status and next step. Report highest impact first.
Route feature decisions to `{{prefix}}feature <id>` and shared design to
`{{prefix}}design project`. Preserve the ID and invalidate affected checks.
Send repairs to `build` and missing checks to `test`. Specify what to repeat. Record explicit acceptance
of any deferred nonblocking risk. Once blockers are resolved and coverage remains
current, set next stage `complete` and suggest `{{prefix}}complete`. No commits.
