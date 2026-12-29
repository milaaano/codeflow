---
name: feature
description: Check one feature's status, discuss its design, resume work or propose an improvement.
---

# feature

Invoke `{{prefix}}feature <id>` explicitly. Follow `workflow/guide.md` and
read `workflow/project.md`. Require an exact stable ID from the Features
section of `workflow/build-plan.md` before using an ID in a path. Accept only
lowercase letters, digits and hyphen-separated segments. Reject path separators.

## Determine status first

Inspect its checklist item, `workflow/features/<id>.md` if present, competing
work, and Git status and history where available. Check other feature branches
for pending closeout even if the default branch still shows the item planned.
Apply the guide's landing proof. Read Status and next step, Current behavior
and Approved design first. Check older records and adoption evidence where
applicable. For a missing, unknown or ambiguous ID or conflicting evidence,
explain the discrepancy and wait. Never guess an ID or overwrite a record.

- **Complete, merge pending** — show the reviewed work, branch, last verified
  operation and pending action. Suggest `{{prefix}}complete` and stop.
- **Completed and merged** — include verified existing capabilities. Check
  today's behavior against the code and landed improvements. Summarize it
  and ask what the developer wants to improve. Wait. For an agreed change
  have them add a draft item to `workflow/build-plan.md` and suggest
  `{{prefix}}plan build` for a new ID linked to the direct parent. A shared
  requirement or contract change goes through its planning stage first.
  Preserve the completed record and release evidence.
- **In progress** — show the design including draft questions, decisions, last
  completed step and next action. Ask whether to resume or change the design.
  Wait for that choice before asking another question. For resume, continue
  the discussion or suggest the recorded command and stop. Before revising,
  confirm which requirement changes.
- **Planned** — verify the three plan approvals, prerequisites and any
  direct parent. Require other active work and pending landing to finish
  first. Ask what this feature should do, using known scope. Wait for input.

## Design one feature

For new or revised work check approved scope and `workflow/architecture.md`.
Resolve outstanding plan changes first. When discussion begins create one
draft from `workflow/templates/feature.md` or continue the same file. Link
it in the checklist as an unchecked `active` item with a relative link on
the ID pointing to `features/<id>.md`. Preserve the description and
relationships. Link the improvement to its direct parent by relative filename. For adopted parents reuse their verified
record or establish it from baseline evidence before linking. Confirm there
is exactly one active item. Keep drafts distinct from approvals.

Ask for the developer's approach first. Challenge one consequential choice
at a time with a specific failure case, trade-off or alternative and wait.
Record unresolved questions and the next action at each pause. Route changes
to product scope, shared architecture or ordering through the guide and
record this ID for return.

Review behavior, exclusions, interfaces, failure cases, prototypes with
approved revisions, files and small ordered steps. Give each acceptance ID
a setup, observable result, required flag and test modes. Propose a fresh
`feature/<id>` branch from the saved default, verifying the base commit
when possible. Keep the base pending for deferred Git or unborn HEAD.
Preserve the original branch and base on rework.

Show the final diff and wait for explicit design approval. Record revision,
plan versions, reasons and dated decisions. Retain earlier designs and evidence,
mark affected checks stale and clear resolved draft questions. Set Status and
next step to `build`, suggest `{{prefix}}build` and stop.
