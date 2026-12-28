---
name: build
description: Implement or hand off one approved feature on its designated Git branch.
---

# build

Invoke `{{prefix}}build` explicitly. Follow `workflow/guide.md` and read
`workflow/project.md` first.

## Entry

Resolve the sole active Build record in `workflow/features/<id>.md`. Verify spec
approval, dependencies, base commit, branch name and Git agreement. Ask the
developer to choose **self** or **delegate** for the feature or individual
steps. Retain existing choices on resume and allow explicit changes. A Build
invocation alone does not delegate implementation.

If the developer has not chosen an owner, wait before making changes.
Before either path, inspect local branches, worktrees, staged and unstaged work
and new files. On the confirmed base at its expected tip, create the agreed
branch with `git switch -c <branch>` carrying only the reviewed planning edits.
If already created, verify the same ID, lineage and scope before resuming or
switching. Stop on unrelated edits at risk, branch collision, wrong base or
missing baseline. Never reset a branch. Verify the current ref, bind the actual
base commit if pending, and record the ownership choices.

## Work and handoff

- Self: provide the relevant spec, files, steps, constraints and done conditions.
  Leave the implementation to the developer and wait. On return, inspect their
  actual changes against the spec. Accept completed work regardless of author.
- Delegate: implement the selected steps only. Run focused existing checks and
  record observations. Preserve developer edits. Leave new test suites to Test.
- Mixed: proceed in dependency order, pausing at each outstanding self step.
  Update progress, remaining work and blockers in the same record. Never expand
  into another feature. Send new material decisions back to Design.

Keep next stage Build until every step has a verifiable handoff. Summarize
the actual diff, branch, completed steps and checks. Then set next stage Test
and suggest `{{prefix}}test`. No checkpoint commits.
