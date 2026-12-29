---
name: workflow-status
description: Report evidence, Git drift and the next useful explicit stage without edits.
---

# workflow-status

Invoke `{{prefix}}workflow-status` explicitly. Follow `workflow/guide.md` and read
`workflow/project.md` first.

## Reconstruct

Read-only at any point. Use optional locks disabled for Git queries. Never
run tests, stage, switch branches, repair records or edit files. Check the
build plan, linked records and available refs for interruptions. Verify
landing with the guide, including follow-up links, local updates still due,
and branches with closed records. Report a pending merge even when the
default branch still shows the feature as planned.

Compare all three working documents to `workflow/history.md` using Checking
approval in the guide. Report Draft, Approved or Changed since approval,
affected work, unresolved saves and missing evidence. Include architecture
in this check. Skip history lookup before first approval. A deferred Git
choice allows planning. Report legacy approval gaps without guessing.

## Brief

Report ordered progress and counts by build plan state, active ID, step owners,
next recorded stage, branch versus base, uncommitted scope, evidence gaps,
open findings by severity and pending closeout operations. Distinguish verified
integration from branch completion. Flag conflicting active records, dependency
gaps, changed requirements, stale evidence and missing history. Ignore example
items. Identify the first ready unchecked feature when idle. Mark uncertainty
unverified. Give one next action and stop. Prioritize conflicts and unfinished
closeout (`{{prefix}}complete`), then missing setup (`{{prefix}}onboard` or
`{{prefix}}adopt`), incomplete saves and the first required planning review:

1. `workflow/project-plan.md` → `{{prefix}}intent`
2. `workflow/architecture.md` → `{{prefix}}design project`
3. `workflow/build-plan.md` → `{{prefix}}plan build`

For a blank worksheet ask the developer to draft it first. Otherwise resume
the interrupted or active ID at its recorded stage, or suggest
`{{prefix}}feature <id>` for the first ready feature. If everything has
landed, report that outcome.
