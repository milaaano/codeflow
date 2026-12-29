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
Report any verified landing without repeating it. Resume at the first unfinished
operation. A previous invocation grants no new Git approval.

## Verify and prepare

Check approved spec, implementation steps, acceptance matrix, current test and
audit snapshots, verdict, finding dispositions, branch, base and working state.
Show every missing, failed or stale requirement. Stop and route discrepancies
per the guide. Require all blockers resolved and explicit developer agreement
on nonblocking exceptions. Never close on uncertain evidence.

Update the same `workflow/features/<id>.md` once with final results, follow-ups,
merge method, closed state and next stage none. Check its item in
`workflow/build-plan.md`, remove the active label, preserve its link and
promote durable decisions into `workflow/project.md`. Report completion on
the feature branch and pending landing until Git confirms integration. Avoid duplicate archives.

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
   work commit and verify its parent (last checkpoint or base), tree and paths.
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
   IDs and actual status before cleanup.
3. Request independent approval for local branch cleanup after proof. Recheck
   the exact branch tip before deletion. If safe deletion refuses a squashed
   branch, explain and ask before force deletion. Ask separately before any
   push, confirming the default branch, upstream and destination. Never force
   push. Report pending actions and suggest `{{prefix}}workflow-status`.
