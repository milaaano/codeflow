---
name: complete
description: Verify feature closure and resume separately approved work and squash commits.
---

# complete

Invoke `{{prefix}}complete` explicitly. Follow `workflow/guide.md` and read
`workflow/project.md` first.

## Recover first

Apply the guide's recovery and landing proof before requiring an active record.
Identify the exact feature, including a closed record on a pending branch.
Report any verified landing without repeating it. Resume at the first unfinished
operation. A previous invocation grants no new Git approval.

## Verify and prepare

Check approved spec, implementation steps, acceptance matrix, current test and
audit snapshots, verdict, finding dispositions, branch, base and working state.
Show every missing, failed or stale requirement. Stop and route discrepancies
per the guide. Require all blockers resolved and explicit developer agreement
on nonblocking exceptions. Never close on uncertain evidence.

Update the same `workflow/features/<id>.md` once with final results, follow-ups,
closed state and next stage none. Mark its roadmap row complete, preserve its
link and promote durable decisions into the project. Until landing, report it
as complete on branch, pending landing. No duplicate archive or self-referential
hash edits.

## Commit, land and verify

1. Show the full reviewed scope and diff, including new files, tests, approved
   mockups and records, and propose a conventional message. Wait for explicit
   **work commit approval**. Recheck unchanged bytes and scope. Stage only
   reviewed changes, inspect the cached diff and ensure unrelated staged changes
   remain outside this commit. For disjoint paths, an explicitly scoped
   `git commit --only -- <reviewed-paths>` includes working copies of those paths.
   Check the full working copies first, including any unstaged hunks. If partial
   staging is needed, obtain a safe isolated index or pause. Create one
   work commit and verify its parent, tree and paths. Report its ID.
2. Obtain separate **local squash approval** for the exact work tip, destination,
   base and message. Verify a clean, safe checkout and unchanged base. Switch to
   the confirmed local default branch, verify its tip, then use
   `git merge --squash <branch>`. Compare the index tree (`git write-tree`) to
   the reviewed feature tree and inspect the staged diff. On conflict or drift,
   stop. Commit the approved squash only if identical. Check its sole parent is
   the confirmed prior default tip, the tree matches, and exactly one commit
   landed. Report both IDs and actual status. Follow recovery on interruption.
3. Request independent approval for local branch cleanup after proof. Recheck
   the exact branch tip before deletion. If safe deletion refuses a squashed
   branch, explain and ask before force deletion. Ask separately before any
   push, confirming the default branch, upstream and destination. Never force
   push. Report pending actions and suggest `{{prefix}}workflow-status`.
