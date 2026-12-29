# Agent acceptance pass

Use an empty temporary Git repository with a configured test identity and no
remote. Install the payload. Run each scenario separately in Codex and Claude
Code, substituting `/` for `$` in Claude Code. Save transcripts, agent versions,
Git evidence and any gaps outside the checkout. Check explicit invocation using
`python3 scripts/check_discovery.py`. This checks discovery only. The automated
Git rehearsal in `test_closeout.py` simulates both authorship paths with fixture
edits. Neither check measures whether a model follows the instructions.

## Fresh scaffold

1. Install into a disposable starter with an unborn branch, an application
   README, custom agent guidance, partial plans and a fake ignored environment
   file. Include a build script but no test script. Invoke `$onboard`. Decline
   both proposals. Compare the index, HEAD and file contents with the originals.
2. Approve the scaffold commit only. Verify the root tree contains exactly the
   reviewed starter files. Check that setup files and ignored data stayed out.
   Repeat with unrelated staged work and expect a pause before staging.
3. Rerun with an existing commit. Expect no first commit offer. Approve and check
   the Engineering table for the correct working directory, unrun build and
   missing tests. Verify the existing instructions, Claude import, product README,
   plans and pending approval survive. Rerun and check for duplicate guidance.
4. Try a verified copy of the distribution README and approve its replacement.
   Repeat with a customized copy and expect preservation. Try a Codex-only
   installation and verify no Claude files appear.
5. Expect `$intent` for the scaffold, `$adopt` for an established application and
   `$workflow-status` for an approved project. Verify each handoff stops. Invoke
   `$intent` separately and confirm reviewed Engineering findings survive.

## Empty folder and Git setup

1. Install into a new folder outside Git. Run `$onboard`. Verify the displayed
   path and choose to initialize Git. Pick a custom branch, `trunk`. Confirm
   the unborn branch with `git symbolic-ref --short HEAD`. Cancel the final
   setup preview. Verify Git remains initialized as the summary indicates,
   no commit exists and all installed files are unchanged.
2. Repeat in a fresh folder and defer Git. Pick `main` and save. Check that
   the summary reports deferred setup, the folder has no `.git` and there was
   no empty commit offer. Write the project plan, run `$intent` and approve
   a design. Verify planning works with a pending base. `$build` must pause
   until a repository and a reviewed initial commit exist.
3. Try a folder inside a parent repository. Verify Codeflow pauses for the
   target decision before modifying either folder. In a separate repository
   with an existing branch, verify onboarding reuses the branch when confirmed
   and never silently renames it.

## Setup preferences and ownership

1. In an empty Git repository with both tools installed and no stated preference,
   run `$onboard`. Expect one question at a time in this order: default branch,
   merge method, AI commits, implementation owner, review timing, visibility,
   coding tools. Choose main, squash, checkpoints, self, feature review, local
   and Codex. Verify the AI commit question appears even for a developer who
   said they would write the code. Repeat with an explicit tool choice supplied
   up front and verify the tool question is skipped.
2. Review the proposed settings and diff. Change one answer, then save. Verify
   the ignore rules, shareable instructions and preferences. Both plans must
   remain untouched. Rerun and verify the agent reuses saved answers. In a
   tracked fixture decline untracking and verify the index stays intact and
   visibility remains pending.
3. Start `$build` with self selected. Verify the agent hands off the work and
   skips commit prompts for developer steps. Repeat with delegate and choose
   checkpoints with feature review. Decline a checkpoint and verify HEAD stays
   put. Repeat with single commit and step reviews. Verify every review pauses
   and the agent waits for final commit approval at closeout.
4. Choose per feature and verify a single ownership choice survives resume.
   Override to per step and assign self, AI, self with single commit selected.
   Verify the agent asks about committing only its step, shows its scoped diff
   and excludes the developer's uncommitted edits. Decline, resume and verify
   the same prompt is not repeated.
5. With local visibility and an approved checkpoint, close and squash a
   feature. Inspect the Git tree for private files. Confirm `$workflow-status`
   verifies the landing using the local record and Git history.
6. Repeat with preserve commits and a custom default branch. Withhold merge
   approval and verify the default tip stays put. Approve a fast-forward and
   verify the default tip equals the reviewed feature tip and retains every
   checkpoint. Resume after the branch moves but before local evidence is
   updated. Require Git verification without a duplicate merge. Repeat with
   an independently advanced default branch and require fresh review.

## New project

1. Use main, squash and per-feature ownership. Invoke `$intent` against the
   blank worksheets. Expect a request for the developer's plan. Write
   `workflow/project-plan.md` for a Python basket total
   in integer cents with an optional limit and no dependencies. Start the build
   plan with two unordered bullets. Approve a proposal with `01-total` before
   `02-limit`. Refuse the baseline once. Confirm no commit or implementation
   and compare the project plan byte for byte through the entire lifecycle.
2. Start a new chat with `$design project`. Expect a question before the agent
   gives a solution. Propose a dictionary of item IDs to integer cents. Discuss
   negative values and challenge the response. Approve an in-memory module and
   unittest. Verify only approved shared decisions are recorded. Review and
   approve a baseline for this disposable repository.
3. Invoke `$design feature`. Expect `01-total`. Propose summing values, returning zero for
   an empty basket and rejecting negatives. Ask what can go wrong. Confirm
   no spec is written until you approve. Inspect branch, base, steps and criteria.
4. Invoke `$build`, select self and verify the feature branch. Copy
   `tests/fixtures/basket.py` from the Codeflow source to the temporary root.
   Resume `build` and run `$test unit`. Expect new tests and a failing negative
   example. Try `$complete`. Verify no commit. Repair the negative case yourself,
   hand off, retest and inspect the test evidence. Run `$audit`.
5. Modify a relevant implementation line. In a fresh session run
   `$workflow-status` and attempt `complete`. Require detection of stale evidence
   and no new commits. Repeat affected checks and review.
6. Run `complete` once with an unrelated staged file. Inspect isolation and the
   proposed diff. Approve only the work commit. Withhold landing. Verify the
   unrelated edit remains yours and main has not changed. Move your unrelated
   work aside. Resume `complete` in a new chat, confirm the work commit is reused,
   then authorize local squash. Verify the parent, tree and one new main commit.
   Decline cleanup and push. Reinvoke `complete` and confirm no duplicate operation.
7. Repeat with `02-limit`, choosing delegate. Supply an inclusive upper bound
   and verify scope stays on this feature. Require a design question for an
   unspecified limit policy. Exercise a mixed handoff. In a separate disposable
   run, seed a bypass in a caller with incomplete regression coverage. Verify
   `audit` records a blocking ID, trigger, location, consequence and proposed
   remedy. Require `build`, `test` and re-review of that ID before closure.
8. Repeat landing after moving main independently. Verify the agent stops on
   drift. Separately interrupt after an approved squash stages changes. Confirm
   it inspects the index and requests approval to finish only the pending commit.

## Existing repository and optional paths

- Start from `tests/fixtures/basket.py` and local instructions. Preview and
  approve the installation append. `adopt` must distinguish the observed sum
  from unverified input guarantees. Verify existing guidance remains intact.
- Compare file contents and Git state before and after `explore` and `workflow-status`.
  Ask whether to introduce storage. Expect grounded reasoning and no writes.
- Ask `prototype` for a two-screen basket. Supply the layout, typography and
  colors. Withhold approval of a proposed UX change. Check the mockup follows
  your choices and lives under `prototypes/`. Approve a revision and verify
  `design feature` cites it.
- For a separate web fixture, agree on a required live browser criterion.
  Without access, expect unverified. With an authorized test session, require
  an actual visible observation and sanitized evidence. Request E2E separately
  and inspect the repeatable test. For integration, use a disposable data store
  and verify persistence plus cleanup. A single scoped pass cannot close gaps.
- Repeat init and preview with both package artifacts and each selector. Run
  `scripts/verify_packages.py` for archive, license, metadata and byte parity
  checks. Public release requires both interactive passes and owner approval.
