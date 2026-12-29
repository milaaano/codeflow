---
name: test
description: Write scoped automated tests and verify the active feature's observable behavior.
---

# test

Invoke `{{prefix}}test [unit|integration|e2e|browser]` explicitly. Follow `workflow/guide.md` and read
`workflow/project.md` first.

## Select checks

Read the active `workflow/features/<id>.md`, approved criteria, `build` handoff,
actual implementation and test conventions. Require the designated branch.
Either authorship path qualifies, including a developer's finished self-step
whose completion you can verify now. Resolve mismatches before testing.

Map every required criterion to observable checks. Without a scope, select
all relevant modes. For an explicit scope, use only that mode and preserve
other current results. Reject unknown scopes. Read the selected references
relative to this skill before starting.

- unit — [logic and boundaries](references/unit.md)
- integration — [real component interactions](references/integration.md)
- e2e — [repeatable journeys](references/end-to-end.md)
- browser — [direct observation](references/browser.md)

## Execute and record

Write or extend meaningful automated tests and fixtures for applicable automated
modes, including negative cases. Reuse adequate existing coverage and explain
why. Run the selected tests, relevant repository checks and actual behavior
where required. Obtain a developer decision before introducing a new framework
or material dependency. Limit edits to tests, fixtures, approved test setup and
records. Do not fix application code or weaken expectations to obtain a pass.

Record snapshot, mode, authored paths, exact commands or steps, environment,
expected and observed results, exit status or evidence links, and gaps for each
criterion. Preserve previous attempts. Assign pass, fail or unverified. Skipped,
missing, unavailable or stale evidence is unverified. A scoped pass cannot satisfy
other required modes. Recompute overall coverage, including earlier current runs.

Update Tests and audit and Status and next step with completed checks and
remaining gaps. A product failure returns to `build`. For design questions
record the interrupted ID and affected checks, then suggest
`{{prefix}}feature <id>` or `{{prefix}}design project` for shared contracts.
Otherwise remain in `test` until every required check passes on current work,
then set next stage `audit` and suggest `{{prefix}}audit`. No commits.
