---
name: build
description: Implement or hand off one approved feature on its designated Git branch.
---

# build

Invoke `{{prefix}}build` explicitly. Follow `workflow/guide.md` and read
`workflow/project.md` first.

## Entry

Resolve the sole active item in `workflow/build-plan.md` and its `build`
record in `workflow/features/<id>.md`. Verify spec approval, dependencies,
current plan approvals, branch name and Git agreement. Verify the repository
root and saved default branch against Git. If deferred, check whether
Git has since been initialized. If still absent, show the exact path and branch
and validate the literal name. Obtain fresh approval before initializing Git
with that branch. Recheck the folder immediately before initialization. Pause
for a parent repository, unresolved branch, unavailable Git or a refusal.

Verify visibility and ignore rules before staging. For an unborn branch offer
the guide's reviewed baseline with separate commit approval. If declined or
nothing can be shared, wait for the developer's first commit. Record verified
Git setup and resolve a pending base against the actual default tip before
creating a feature branch. Resolve any discrepancy with a recorded base first.

Retain recorded assignments on resume. Allow explicit overrides. For new work
apply Implementation owner from the approved settings:
- `self` or `delegate`: use the saved assignment for the feature.
- `feature`: ask “Who will implement this feature?” once. Offer **Me**, **AI**
  or **Decide per step**.
- `step` or a per-step override: ask **Me** or **AI** before each unassigned
  step. Save the per-step mode even if the first steps have the same owner.

Wait for an assignment before starting its work. Save the chosen mode and
step owners on the feature branch. Review and commit approvals never assign work.

Before starting work, inspect local branches, worktrees, staged and unstaged work
and new files. On the confirmed base at its expected tip, create the agreed
branch with `git switch -c <branch>` carrying only the reviewed planning edits.
If already created, verify the same ID, lineage and scope before resuming or
switching. Stop on unrelated edits at risk, branch collision, wrong base or
missing baseline. Never reset a branch. Verify the current ref and owners.

## Work and handoff

- Self: provide the relevant spec, files, steps, constraints and done conditions.
  Leave the implementation to the developer and wait. On return, inspect their
  actual changes against the spec. Accept completed work regardless of author.
- Delegate: implement the selected steps only. Run focused existing checks and
  record observations. Preserve developer edits. Leave new test suites to `test`.
- Mixed: proceed in dependency order, pausing at each outstanding self step.
  Update progress, remaining work and blockers in the same record. Never expand
  into another feature.

For every owner record approved implementation decisions in Decision history.
Send feature design changes to `{{prefix}}feature <id>`, shared contracts
to `{{prefix}}design project` and order changes to `{{prefix}}plan build`.
Record the return ID and affected checks in Status and next step.

## Review and checkpoints

Apply Review timing to every owner. For `every`, show the step diff, observed
checks and open issues and wait for review approval before the next step.
For `feature`, present one combined review at the end. Offer a final walkthrough
in either case. Record reviews and choices in the feature file. On resume,
recheck the actual diff before relying on recorded reviews.

After each finished implementation step, following any required step review:
- Developer step: leave commits to the developer.
- AI step in per-step or mixed work: always ask “Commit this step?” even with
  `single`. Exclude developer edits and previously declined changes.
- Fully delegated feature: ask after each step for AI commits `checkpoint`.
  With `single`, leave the work for the final commit at `complete`.

For each offer show the exact step paths, diff and proposed message before
asking. Wait for explicit approval of that commit independently of review.
If declined, leave the changes in place and continue. Use the guide's Git
rules to isolate approved changes. If isolation is uncertain, pause. Record
the answer and any verified commit ID against the step. Recheck history on
resume to avoid duplicate offers or commits. Keep the original feature base.

Update Status and next step at each pause. Keep next stage `build` until all
steps and required reviews are verified. Summarize the actual diff from the base, branch, owners,
completed steps and checks. Set next stage `test` and suggest `{{prefix}}test`.
