---
name: design
description: Discuss and approve shared architecture or one feature from the build plan.
---

# design

Invoke `{{prefix}}design project` or `{{prefix}}design feature [id]` explicitly. Follow
`workflow/guide.md` and read `workflow/project.md`, `workflow/project-plan.md`
and `workflow/build-plan.md` first.

## Peer review

Require an approved project and an explicit mode. Read the relevant code and
records. If the developer has not proposed the next material decision, ask for
their initial approach and stop before proposing your own. Do not ask again for
an answer already supplied. After their proposal, lead with your engineering
judgment. Explain what holds up, a concrete failure or trade-off, and any stronger
alternative. Invite rebuttal and wait. Repeat only for decisions that matter.
Separate unresolved questions from agreed constraints. Show the resulting draft
and wait for explicit approval of this revision before writing it.

## Project mode

Discuss boundaries shared across features, data ownership, interfaces, technology,
deployment and engineering conventions only where relevant. Trace choices to
build plan needs. Record approved architecture with decision IDs, rationale and
affected contracts in `workflow/project.md`. Flag invalidated feature evidence and return
affected work to `design`. Do not activate a new feature. Suggest `design feature`.

## Feature mode

Resolve one stable ID in the build plan. With no ID, resume the active feature
or propose the first unchecked item whose dependencies are satisfied. Check
the developer's requirements, dependencies, existing behavior, pending
landing and any other active work. Reject ambiguous or competing selections.
Read its existing record if present. If a new project-wide decision is necessary,
pause for `{{prefix}}design project` and resume this same ID afterward.

Draft behavior, exclusions, interfaces, failure cases, approved prototype links,
files, small ordered steps and acceptance IDs. Give each criterion a setup,
observable outcome, required flag and applicable test modes. Check for missing
edge cases, contradictory requirements, redundant work and guesses a builder
would need to make. Record a new `feature/<id>` or agreed feature branch
from the saved default branch. Verify the base ref and commit when available.
For deferred Git or an unborn branch, mark the base commit pending. Explain
that `build` needs a verified repository and approved starting commit.

On approval, create `workflow/features/<id>.md` from
`workflow/templates/feature.md` or update the same record without losing history.
Record the approved revision and rationale, invalidate affected stale results,
mark only that unchecked item `active` in `workflow/build-plan.md` with a relative
link to the feature record, and set next stage `build`. Check
that exactly one ID is active and recommend `{{prefix}}build`. No implementation.
