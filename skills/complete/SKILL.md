---
name: complete
description: Verify feature closure and land reviewed work by squash or fast-forward.
---

# complete

Invoke `{{prefix}}complete` explicitly. Follow `workflow/guide.md` and read
`workflow/project.md` first.

## Recover first

Apply the guide's recovery and landing proof before requiring an active record.
Identify the exact feature, including a closed record on a pending branch.
Use the merge method recorded at closeout for recovery. For a new closeout,
read Merge method from Workflow preferences and resolve any pending choice.
For a verified landing reconcile any outstanding local behavior updates
below and stop without repeating Git operations. Resume at the first unfinished
operation. A previous invocation grants no new Git approval.

## Verify and prepare

Check current plan approvals, approved spec, implementation steps, acceptance
matrix, test and audit snapshots, verdict, finding dispositions, branch,
base and working state.
Show every missing, failed or stale requirement. Stop and route discrepancies
per the guide. Require all blockers resolved and explicit developer agreement
on nonblocking exceptions. Never close on uncertain evidence.

Update the same `workflow/features/<id>.md` once with final results, follow-ups,
original release behavior, reviewed base and merge method. Set closeout
state to closed and next stage to none. Set Status to Completed. Derive
merge status from Git when reading it. Report pending merge until verified.
Check its item in `workflow/build-plan.md`, remove the active label, keep the link and
record lasting limitations or follow-ups in `workflow/project.md`. Use the
planning skills for changed shared rules. Keep the approved build-plan version
when only progress changed.

## Improvements and current behavior

Prepare Current behavior for the release. For a standalone feature without
an Improves relationship, skip the parent edits. For improvements compare
the checklist with the child's backlink, the direct parent's release and
the relevant code. Resolve missing, inconsistent or cyclic links before
closeout. Prepare these updates for review:

- Describe the integrated behavior in the new record. Link the child back to
  the direct parent. Add one relative child link under Direct improvements in
  that parent. Append one dated decision there explaining what this ID changed
  and which part of an earlier rule it supersedes.
- Walk further ancestors and affected records. Correct obsolete Current
  behavior summaries. Keep links direct and preserve sibling links. Keep
  prior approved designs, original completion and release evidence intact.
  Implementation and replacement tests belong to the new feature.

With tracked records include these edits in the reviewed work commit and
landing. Verify integrated behavior against the recorded landing tree. Treat the branch's summary as proposed until integration. With local
records store proposed edits and expected prior contents in the child's
Completion section before landing. After verifying landing, apply missing
edits once, verify both link directions and record the result locally.
On retry compare actual summaries, links and decision IDs with the proposal.
Skip applied parts, pause on competing edits and finish any missing updates
before cleanup. Verify links and summaries against the landed version for
both visibility modes. Never mark an unmerged improvement as current.

## Commit, land and verify

1. Show the full reviewed diff from the original base, including any checkpoints,
   new files, tests, approved mockups and records. Verify checkpoint history.
   For `local` visibility, exclude private records from staging and record the
   reviewed Git tree, work tip and verified landing in the local feature file
   as each becomes known. If checkpoints already contain the entire reviewed
   change, confirm that tip with the developer and skip an empty work commit.
   Otherwise show remaining paths and propose a conventional message. Wait for explicit
   **work commit approval**. Recheck unchanged bytes and scope. Stage only
   reviewed changes, inspect the cached diff and ensure unrelated staged changes
   remain outside this commit. For disjoint paths, an explicitly scoped
   `git commit --only -- <reviewed-paths>` includes working copies of those paths.
   Check the full working copies first, including any unstaged hunks. If partial
   staging is needed, obtain a safe isolated index or pause. Create the final
   work commit and verify its parent (last reviewed tip or base), tree and paths.
   Report its ID.
2. Show the exact local default branch, original base, reviewed work tip and
   proposed merge method. For squash show the new message. For preserve show
   the commits that will land. Obtain separate **local merge approval**.
   This covers the specified landing, including its squash commit if chosen.
   Verify a clean, safe checkout and unchanged base. Switch to the default
   branch and recheck its tip, feature tip and scope. Use the approved commit
   ID for `<work-tip>`. Stop on conflict or drift and follow the guide's recovery.
   - `squash`: run `git merge --squash <work-tip>`. Inspect the staged diff and
     compare `git write-tree` to the reviewed tree. Commit only if identical.
     Verify a single new commit with the original base as its sole parent.
   - `preserve`: verify the original base is an ancestor of the reviewed tip.
     Run `git merge --ff-only <work-tip>`. Verify the default branch now points
     to that exact tip with all checkpoints intact. Never fall back to squash
     or create a merge commit when fast-forward fails.

   Verify the landing tree matches the reviewed tree. Report work and landing
   IDs and actual status. Finish the local updates above before cleanup.
3. Request independent approval for local branch cleanup after proof. Recheck
   the exact branch tip before deletion. If safe deletion refuses a squashed
   branch, explain and ask before force deletion. Ask separately before any
   push, confirming the default branch, upstream and destination. Never force
   push. Report pending actions and suggest `{{prefix}}workflow-status`.
