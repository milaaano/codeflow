---
name: onboard
description: Set up Git, working rules and coding tools for a new project before planning.
---

# onboard

Invoke `{{prefix}}onboard` explicitly. Follow `workflow/guide.md` and read
`workflow/project.md` first.

## Check the starting point

Show the absolute target folder. Check whether Git is available and whether the
target is a worktree root, a subfolder of another repository or outside Git.
If inside a parent repository, show both paths and pause for the intended root.
If Git reports an unexpected error or unreadable repository, pause before
initializing anything. In a repository, inspect the branch, HEAD and status.
Check for existing work in
`workflow/project-plan.md` and `workflow/build-plan.md` by comparing against
the installed templates when possible. Inspect only enough to identify prior
work. Preserve both plans.
If already approved, suggest `{{prefix}}workflow-status` and stop.

Distinguish starter examples from shipped behavior. Ask if unclear. For an
established app, suggest `{{prefix}}adopt` and stop. Ignore Codeflow's own files
when identifying an empty project. Survey a scaffold if present, then ask the
setup questions. After the questions, offer a scaffold commit if applicable,
preview visibility and setup edits together, and wait for approval.

## Ask setup questions

For the `adopt` baseline, use just this question list with the existing
repository. Return the answers for the reviewed baseline proposal.

Ask one question at a time in order, using selectable prompts when available.
Wait for each answer. On reruns show saved preferences and let the developer
revise them. Ask only for missing or changed answers. Reuse explicit installation
choices. Treat placeholders and pending choices as unanswered. A saved preference
never authorizes a Git operation. Before asking, reuse a legacy confirmed
default branch or clearly approved squash policy. Resolve conflicting entries
with the developer. Keep unverified choices pending.

1. **Initialize Git in `<absolute path>`?** Ask only outside Git. Offer **Yes**
   or **Skip for now**. Explain that planning can continue but `build` needs a
   repository and an approved starting commit. If Git is unavailable,
   skip this prompt and defer setup. Remember a deferral on reruns unless
   the developer requests initialization or a repository now exists.
2. **Which branch should Codeflow use as the default?** Offer **main** or
   **Enter a custom name**. Show an existing branch if detected. Reuse an
   earlier confirmed default branch. Validate the literal branch name with
   `git check-ref-format --branch` when available. Reject shorthand expansions.
   If initialization was approved, confirm the same folder is still outside
   Git and run `git init -b <chosen-name>` there with the name as one literal
   argument. Verify the root and symbolic HEAD.
   Report the result immediately. For an existing repository with a different
   unborn branch, show the exact proposed rename and ask permission before
   changing it. Never rename a branch with history during setup. If a chosen
   branch cannot be verified, save its name and mark Git setup pending.
   Use `verified` for a confirmed local branch or matching unborn HEAD and
   `deferred` when initialization is skipped. Explain that every feature starts
   on a new branch from the selected default.
3. **How should finished features merge into `<chosen-name>`?** Offer **Squash**
   (`squash`, one commit per feature) or **Keep individual commits** (`preserve`,
   fast-forward only, pause for review if the default branch has moved).
4. **When AI implements a feature, how should it group commits?** Collect
   this choice even for developers who write all code.
   Offer **Checkpoint commits** (`checkpoint`, ask after each finished step)
   or **One commit** (`single`, wait until feature closeout). Reuse legacy
   Offer checkpoint commits values `enabled` and `disabled` as `checkpoint`
   and `single` respectively. Explain that in per-step or mixed work the AI always asks
   “Commit this step?” after its own steps. The developer handles their steps.
5. **Who writes the code by default?** Offer **Me** (`self`), **AI**
   (`delegate`), **Decide per feature** (`feature`) or **Decide per step**
   (`step`). Explain that the developer can override the default at `build`.
6. **When should we review the work?** Offer **After each step** (`every`)
   or **Once per feature** (`feature`). Review timing is independent of commits.
7. **Should Codeflow files be shared through Git or kept local?**
   - **Shared** (`tracked`) — share plans, skills and reviews across checkouts.
   - **Local** (`local`) — keep these on this machine. Explain that ignore
     rules reveal paths and another checkout needs its own installation and
     records. Keep `AGENTS.md` suitable for sharing.
8. **Which coding tools will you use?** Offer **Codex**, **Claude Code** or
   **Both** only if unknown. Save `codex`, `claude` or `both`. Folder presence alone does not establish intent.
   Check selected skills under `.agents/skills/` and/or `.claude/skills/`
   and the Claude entry file when applicable. Report missing files and the
   matching `init --agent` option. Keep other tools intact.

## Offer the first scaffold commit

Skip this offer unless Git setup is verified, HEAD is unborn and an application
scaffold exists. An empty folder with only Codeflow files skips it. Inspect
the index, working tree and untracked paths. Identify starter files such as sources,
manifests, lockfiles and a safe project ignore file. Exclude Codeflow files,
agent instructions, copied workflow documentation, secrets, dependencies,
caches, generated output and unrelated work. Keep existing staged selections
intact. If the index includes unrelated work or a candidate has partially
staged edits, pause for the developer to resolve the selection.

Verify the chosen branch. Show the branch, exact paths, diff including new files
and message `chore: scaffold application`. Explain that the commit is local.
Ask once “Create the initial scaffold commit and continue onboarding?”
Offer **Yes (recommended)** and **Continue without committing**.
If declined, continue setup without staging. If no safe candidate exists,
skip the question, explain why and continue without a commit.

Only after explicit approval, recheck the unborn branch name and reviewed contents.
Stage just the agreed paths and compare the entire staged diff with the proposal.
Stop on drift. Commit locally, verify the root commit's branch, tree and scope,
and report its ID. Never push. The later planning baseline is a separate choice.

## Survey the scaffold

Inspect manifests, lockfiles, workspace and runtime configuration, source
layout, scripts, representative tests and existing guidance. Identify the
project name, stack, package manager, setup requirements, paths and conventions
with file evidence. In a workspace distinguish root commands from package ones.
List the available development, build, start, lint, format, typecheck and test
commands with working directories and prerequisites. Flag missing test scripts,
conflicting evidence and unknowns. Distinguish a configured command from an
observed pass. Report any combined verification command and existing CI checks.
Do not install dependencies, run project scripts, edit CI or read secrets.

## Apply visibility in the setup proposal

Inspect existing ignore rules and, in a repository, tracked paths. Include
missing rules for detected build output, caches, dependencies and private
environment files.
Retain existing rules and exceptions. For `tracked`, report ignore conflicts
and propose only the changes needed to share the workflow.

For `local`, propose root rules for `/workflow/`, `/.agents/`,
`/.claude/` and `/CLAUDE.md`. Narrow them to Codeflow-owned paths in shared
directories. Preserve unrelated tracked files and custom instructions. Replace
only the generated Codeflow block in `AGENTS.md` with public project guidance
without private paths or plan references. Check the result with `git check-ignore`
when initialized. Otherwise flag ignore verification as pending before staging.
If any workflow paths are already tracked, explain that ignore rules alone
cannot untrack them. Show exact paths and ask separately “Remove these files
from Git tracking and keep the working copies?” Wait until the setup diff is
approved too. Only then use `git rm --cached` on the separately approved paths.
Never force or delete local files. If declined or incomplete, report visibility
as pending. Verify the index and working copies. A commit needs fresh approval.

## Review setup edits

When changing the selected branch after initialization, recheck the actual
branch and request approval for any rename as in question 2. Keep Git setup
pending if the new selection cannot be verified. Recompute affected choices
and proposed edits when an answer changes.

Show one summary of all choices, the project path, Git status and any actions
already taken. Include one proposed diff covering ignore rules and the files
below. Explain that any Git initialization, branch changes and approved commits
already made will persist. Report deferred setup and any remaining checks.
Ask “Save these settings and apply the file changes?” Offer **Save**,
**Change an answer** (revise and preview again) and **Cancel**. Only Save
authorizes applying the proposed edits. Skip the proposal if no edits are needed.

- In `workflow/project.md` under Workflow preferences save Default branch,
  Git setup, Merge method, AI commits, Implementation owner, Review timing,
  Workflow visibility and Coding tools (`codex`, `claude` or `both`). Keep plain fields such as
  `- Workflow visibility: local` so reinstalls respect visibility. Migrate
  prior branch and checkpoint choices in the reviewed diff, resolving conflicts
  with the developer. Merge verified scaffold findings into Engineering using
  the existing fields and command table, citing sources. Mark unrun checks
  unknown. Preserve project state, origin, approvals and plans.
- In `AGENTS.md`, add or refresh a concise project section with the name,
  conventions, common commands and test availability. Keep the installed
  Codeflow block intact for tracked setups. In an installed `CLAUDE.md`, fill a missing or
  placeholder title and retain the `@AGENTS.md` import for shared guidance.
  Preserve custom instructions, titles and imports. Skip absent Claude files.
- Replace a root `README.md` only when verified as an unmodified copy of
  Codeflow's distribution README, for example by comparing with the matching
  package copy or obtaining explicit developer confirmation of its provenance.
  A heading alone is insufficient. Propose a short project README with the
  confirmed name, known purpose and available commands. Preserve missing,
  customized, ambiguous and product READMEs.

Skip linked files and flag conflicting instructions for the developer.
Recheck each file against the reviewed version before editing. Stop on drift,
avoid duplicate sections or rows on reruns, and verify the resulting diff.
Leave setup edits uncommitted.

## Hand off

Report the commit outcome, stack, commands, testing and CI gaps, saved choices,
agent setup, changed files and unresolved issues. Point the developer to
`workflow/project-plan.md` to write in their own words. They can supply a
technical checklist in `workflow/build-plan.md` or ask `{{prefix}}intent` to
draft it from their plan. End with `{{prefix}}intent` and wait for invocation.
