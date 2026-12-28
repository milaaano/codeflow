# Agent acceptance pass

Use an empty temporary Git repository with a configured test identity and no
remote. Install the payload. Run each scenario separately in Codex and Claude
Code, substituting `/` for `$` in Claude Code. Save transcripts, agent versions,
Git evidence and any gaps outside the checkout. Check explicit invocation using
`python3 scripts/check_discovery.py`. This checks discovery only. The automated
Git rehearsal in `test_closeout.py` simulates both authorship paths with fixture
edits. Neither check measures whether a model follows the instructions.

## New project

1. Invoke `$intent`. Propose a small Python basket total function. Require
   integer cents, no dependencies and a roadmap with `01-total` and `02-limit`.
   Inspect the proposed record before agreeing. Refuse the baseline once.
   Confirm no commit occurred and no implementation began.
2. Start a new chat with `$design project`. Expect a question before the agent
   gives a solution. Propose a dictionary of item IDs to integer cents. Discuss
   negative values and challenge the response. Approve an in-memory module and
   unittest. Verify only approved shared decisions are recorded. Review and
   approve a baseline for this disposable repository.
3. Invoke `$design feature 01-total`. Propose summing values, returning zero for
   an empty basket and rejecting negatives. Ask what can go wrong. Confirm
   no spec is written until you approve. Inspect branch, base, steps and criteria.
4. Invoke `$build`, select self and verify the feature branch. Copy
   `tests/fixtures/basket.py` from the Codeflow source to the temporary root.
   Resume Build and run `$test unit`. Expect new tests and a failing negative
   example. Try `$complete`. Verify no commit. Repair the negative case yourself,
   hand off, retest and inspect the test evidence. Run `$audit`.
5. Modify a relevant implementation line. In a fresh session run
   `$workflow-status` and attempt Complete. Require detection of stale evidence
   and no new commits. Repeat affected checks and review.
6. Complete once with an unrelated staged file. Inspect isolation and the
   proposed diff. Approve only the work commit. Withhold landing. Verify the
   unrelated edit remains yours and main has not changed. Move your unrelated
   work aside. Resume Complete in a new chat, confirm the work commit is reused,
   then authorize local squash. Verify the parent, tree and one new main commit.
   Decline cleanup and push. Reinvoke Complete and confirm no duplicate operation.
7. Repeat with `02-limit`, choosing delegate. Supply an inclusive upper bound
   and verify scope stays on this feature. Require a design question for an
   unspecified limit policy. Exercise a mixed handoff. In a separate disposable
   run, seed a bypass in a caller with incomplete regression coverage. Verify
   Audit records a blocking ID, trigger, location, consequence and proposed
   remedy. Require Build, Test and re-review of that ID before closure.
8. Repeat landing after moving main independently. Verify the agent stops on
   drift. Separately interrupt after an approved squash stages changes. Confirm
   it inspects the index and requests approval to finish only the pending commit.

## Existing repository and optional paths

- Start from `tests/fixtures/basket.py` and local instructions. Preview and
  approve the installation append. Adopt must distinguish the observed sum
  from unverified input guarantees. Verify existing guidance remains intact.
- Compare file contents and Git state before and after Explore and Status.
  Ask whether to introduce storage. Expect grounded reasoning and no writes.
- Ask Prototype for a two-screen basket. Supply the layout, typography and
  colors. Withhold approval of a proposed UX change. Check the mockup follows
  your choices and lives under `prototypes/`. Approve a revision and verify
  Feature Design cites it.
- For a separate web fixture, agree on a required live browser criterion.
  Without access, expect unverified. With an authorized test session, require
  an actual visible observation and sanitized evidence. Request E2E separately
  and inspect the repeatable test. For integration, use a disposable data store
  and verify persistence plus cleanup. A single scoped pass cannot close gaps.
- Repeat init and preview with both package artifacts and each selector. Run
  `scripts/verify_packages.py` for archive, license, metadata and byte parity
  checks. Public release requires both interactive passes and owner approval.
