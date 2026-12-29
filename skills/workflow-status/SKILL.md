---
name: workflow-status
description: Report evidence, Git drift and the next useful explicit stage without edits.
---

# workflow-status

Invoke `{{prefix}}workflow-status` explicitly. Follow `workflow/guide.md` and read
`workflow/project.md` first.

## Reconstruct

Read-only at any point. Use read-only Git inspection with optional locks disabled.
Do not run tests, stage, switch branches, repair records or change files. Inspect
`workflow/project-plan.md`, `workflow/build-plan.md` and linked records, including
affected local branches, working state, base and history. Apply the guide's
recovery and landing proof for the selected visibility. For a new project
suggest `{{prefix}}onboard` if setup is pending, then writing the project plan
if it is blank, or `{{prefix}}intent` if the build plan needs review. For an
unassessed existing app suggest `{{prefix}}adopt`. Never infer missing approvals.

## Brief

Report ordered progress and counts by build plan state, active ID, step owners,
next recorded stage, branch versus base, uncommitted scope, evidence gaps,
open findings by severity and pending closeout operations. Distinguish verified
integration from branch completion. Flag conflicting active records, dependency
gaps, changed requirements, stale evidence and missing history. Ignore example
items. Identify the first ready unchecked feature when idle. Mark uncertainty
unverified. Give one next command or the exact decision needed, prioritizing drift
and unfinished landing before new work. Never invoke it yourself.
