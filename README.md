# Codeflow

Codeflow is a repository-local development workflow for Codex and Claude Code.
Draft the product plan, architecture and build order in your own words. Review
each with your agent, then design and deliver one feature at a time. The
Markdown records let you pick up where you stopped in a new session.

## Install from a local archive

From the unpacked Codeflow folder, choose **one** of the following commands
to install the CLI from a verified local build. For Python, use a virtual
environment. These commands assume the provisional version below.

```sh
npm install -g ./dist/codeflow-local-0.0.0.tgz
# Or, in an active Python virtual environment
python3 -m pip install ./dist/codeflow_local-0.0.0-py3-none-any.whl
```

Run `codeflow init --dry-run` in the target repository, then `codeflow init`
after reviewing the preview. To skip a global install entirely, use the source
commands below. The ZIP also includes the generated resources.

## Try it from source

This is a local development build. The provisional package ID is
`codeflow-local`, version `0.0.0`. Neither registry is required. Use Python 3.11+
to generate the resources. Then choose either Node 20+ or Python 3.11+ to
install. These are provisional baselines. From the **Codeflow source root**:

```sh
python3 scripts/build_payload.py
target="$(mktemp -d)"
node installers/npm/cli.mjs init "$target" --dry-run
node installers/npm/cli.mjs init "$target"
echo "$target"
```

For an existing project set `target` to its root instead.
The equivalent Python command after generation is:

```sh
PYTHONPATH=installers/python/src python3 -m codeflow.cli init "$target"
```

Open the target as a trusted project in your chosen agent. Start a fresh session
and invoke `$onboard` in Codex or `/onboard` in Claude Code for a fresh scaffold
or empty folder. For an established application use `adopt`. The installer only copies files.
It never runs model requests, commits, or changes Git settings. Once installed,
the workflow needs no Codeflow process or registry connection.

## From a project idea to the first feature

1. Run `onboard` in the project folder. Review the path, choose your working
   rules and approve the proposed setup edits. You can plan before initializing Git.
2. Write **`workflow/project-plan.md`** and invoke `intent`. The agent explains
   why each missing detail matters and asks one question at a time. Edit the
   plan yourself and approve the release scope when it reflects your intent.
3. Sketch **`workflow/architecture.md`**. Invoke `design project` to discuss
   boundaries, data ownership, interfaces and trade-offs. Approve the agreed
   design before ordering the work.
4. Draft **`workflow/build-plan.md`**. Plain bullets are enough. Invoke
   `plan build` to review coverage, dependencies and order. A reviewed list
   for a short link service might start like this.

   ```md
   - [ ] 01-create-link — Validate a URL, save it and return a short code.
   - [ ] 02-redirect — Resolve a code. Depends on 01-create-link.
   ```

5. Invoke `feature 01-create-link`. Discuss the intended behavior and approve
   the design and acceptance criteria. Continue with `build`, `test`, `audit`
   and `complete`. Run `workflow-status` at any time for a read-only summary.

### Approved versions

`workflow/project.md` holds settings, engineering facts and the status of each
plan. Each completed plan you approve gets one dated entry in
`workflow/history.md` with its version, changes, rationale and a way to
retrieve the exact text. Drafts, open questions and checklist progress stay
out of this timeline. A change that affects another plan creates a review
reminder beside that plan.

With shared files, review a separate commit proposal at each approval.
Find an approved copy in the commit introducing its history heading. For
local files or deferred Git, follow the snapshot link, for example
`workflow/history/architecture-v2.md`. If you defer a shared commit,
Codeflow keeps the approved version so you can resume without duplicating
its entry.

### What happens when you revisit a feature?

| State | First action of `feature <id>` |
| --- | --- |
| Planned | Check prerequisites and ask what the feature should do. |
| In progress | Show the design and last step. Offer to resume or revise. |
| Complete, merge pending | Identify the unfinished operation and suggest `complete`. |
| Completed and merged | Describe current behavior and ask what you want to improve. |

Each feature has one `workflow/features/<id>.md`. Read the top for status,
next action and current behavior. The rest preserves design revisions, ordered
steps, decision history, test results, audit findings and the original release.

An improvement gets a fresh ID. For example, `04-anonymous-links` and
`07-custom-codes` both improve `01-create-link`. A later change to anonymous
expiry improves `04` directly. Use `Improves 04-anonymous-links.` in its row.
The improvement links to its parent, and each parent lists its direct
improvements. When expiry changes, update the summaries in both `01` and
`04` while keeping the original release evidence. Dependencies still use
`Depends on`.

### What onboarding asks

Codeflow asks one question at a time. It reuses saved answers on repeat runs.
Every feature gets a new branch from your chosen default.

| Question | Choices |
| --- | --- |
| Initialize Git here? | Only outside Git. Initialize now or defer until before the first build. |
| Default branch | `main` or a custom name |
| How should features merge? | Squash into one commit or preserve individual commits by fast-forward |
| How should AI group commits? | Offer checkpoints after each step or wait for one final commit |
| Who writes the code by default? | You, AI, decide per feature or decide per step |
| When do you review? | After each step or once per feature |
| Where do workflow files live? | Shared through Git or local with ignore rules |
| Which tools do you use? | Codex, Claude Code or both, if still unknown |

If you approve Git initialization, Codeflow creates the repository after you
choose a branch. The final preview lists Git actions already taken and shows
the proposed file edits. Cancelling at this point leaves the repository and
any separately approved scaffold commit in place. An empty folder containing
only Codeflow files skips the scaffold commit offer.

You can override ownership at `build`. Even if you usually write all the code,
`onboard` asks how AI should group commits for a delegated feature. In per-step
or mixed work the agent asks after each step it implements. You handle your
own step commits. Each checkpoint needs separate approval.

For example, choose one review per feature, AI checkpoints and squash. You can
save individual steps on the feature branch, review the full diff once and
land one commit on the default branch.

## Installer behavior

```text
codeflow init [target] [--agent codex|claude|both] [--dry-run] [--merge-instructions]
```

The target defaults to the current directory. Both agents are selected unless
specified. Codex reads `.agents/skills` and `AGENTS.md`. Claude Code reads
`.claude/skills` and `CLAUDE.md`, which imports `AGENTS.md`. Both use
`workflow/guide.md`, `workflow/project.md` and `workflow/templates/feature.md`.
The workflow license, attribution and version are included under `workflow/`.

- Preview lists destinations without writing. A conflict returns a nonzero exit
  code even in preview. Review the proposed additions and use
  `--merge-instructions` to authorize appending them to existing entry files.
  Existing guidance is retained. An already included block is skipped.
- Repeating init skips identical assets and preserves all three plans,
  planning history and project context.
  Feature history, prototypes and unrelated files stay untouched. For other
  managed differences, init stops before writing. Install into a separate empty
  directory, compare the reported paths and reconcile them manually.
- Use a trusted target and avoid concurrent writers. Preflight refuses symlinks
  and incompatible destinations. Exclusive creation and read-back catch errors.
  Installs are not atomic across files. After an I/O failure inspect the target
  and rerun preview. On systems with symlinked ancestors use a physical path.

## Commands

| Codex | Claude Code | Purpose |
| --- | --- | --- |
| `$onboard` | `/onboard` | Choose setup preferences and review the scaffold and instructions. |
| `$intent` | `/intent` | Clarify and approve product scope. |
| `$adopt` | `/adopt` | Verify existing capabilities and identify the next planning stage. |
| `$design project` | `/design project` | Record shared architectural contracts and reasons. |
| `$plan build` | `/plan build` | Agree on feature order, prerequisites and IDs. |
| `$feature 01-search` | `/feature 01-search` | Check status and design, resume or improve a feature. |
| `$build` | `/build` | Choose self or delegate per feature or step and implement on its branch. |
| `$test` | `/test` | Author tests, run them and record observed outcomes by criterion. |
| `$audit` | `/audit` | Inspect the actual change, report blockers and recheck fixes. |
| `$complete` | `/complete` | Check evidence, update records, review the commit and land with approval. |
| `$explore` | `/explore` | Discuss a repository question without changes. |
| `$prototype` | `/prototype` | Create disposable mockups under `prototypes/` from your direction. |
| `$workflow-status` | `/workflow-status` | Read progress, Git state, missing evidence and the next action. |

Invoke each stage separately. Work on one active feature per checkout.

```text
onboard → intent → design project → plan build
                                         ↓
                                  feature <id> → build → test → audit → complete
```

For an existing application, start with `adopt`. It inventories shipped
behavior and suggests the first planning stage that still needs review.
When updating an older installation, compare the managed files with a fresh
install and reconcile conflicts before using the new commands. Keep the
project's plans, feature files and original approval evidence. Review the
proposed transfer of older design decisions from `project.md` to
`architecture.md`. Confirm any version whose approval cannot be verified.

On a fresh scaffold with no commits, `onboard` offers a local first commit
of reviewed application files. You can decline and still review the setup diff.
It records the stack, conventions and available commands in the Engineering
section of `workflow/project.md` and updates agent guidance after approval.
It can replace a verified, unchanged copy of Codeflow's README with a short
project introduction. Setup edits stay uncommitted for review before `intent`.

For example, propose how retries should behave in `$feature 02-retry`.
After approving the spec, invoke `$build` and choose **self** for storage and
**delegate** for the handler. `build` hands you the storage step and waits.
Resume `build` after your edits. Both paths use the same
`workflow/features/02-retry.md`. An important new contract reopens `design project`.

### Testing and evidence

Unscoped `test` selects applicable modes. Add `unit`, `integration`, `e2e` or
`browser` to target one, for example `/test integration`. Unit and integration
checks exercise boundaries at different levels. E2E writes a repeatable
journey using the project's harness. Browser requires direct interaction with
an authorized development or test session, for example through Chrome DevTools
MCP. No browser connection is installed by Codeflow. Missing required evidence
stays unverified. Tests, reviews and requirements are linked to the examined
revision. Recheck affected evidence after changes.

### Git and recovery

Planning and design can continue with Git deferred. Before starting a feature,
`build` verifies the repository, default branch and starting commit. If needed,
it asks permission to initialize Git and separately offers a reviewed baseline.
It creates a fresh feature branch or resumes the one recorded for that feature.

`complete` reviews the whole feature, asks to commit any remaining work and
requests separate approval to merge locally. Squash creates one new commit
on the default branch. Preserve advances it to the reviewed feature tip with
`git merge --ff-only`, keeping each checkpoint. If the base has moved, pause
for reconciliation and fresh review. Cleanup and push require separate approval.
Use `workflow-status` to check integration and `complete` to resume after an
interruption.

These gates are instructions for an agent. They provide no Git hooks, CI
enforcement or guarantee of model compliance. Inspect proposed actions and
keep secrets and personal data out of workflow records.

## Develop and verify

Edit `skills/` and `templates/`. The generator renders agent-specific invocation
syntax, metadata and both installers' identical UTF-8 payloads. Generated files
are ignored by Git. Regenerate before packaging. Run from the source root:

```sh
python3 scripts/build_payload.py
python3 scripts/build_payload.py --check
python3 -m unittest discover -s tests -v
```

For package checks use a development environment with npm, pip, venv, build,
setuptools>=77.0.3, wheel and twine installed. Run `python3 scripts/verify_packages.py`.
It builds local archives in `dist/` and tests installations in temporary projects.
Use `python3 scripts/check_discovery.py` with both agent CLIs available for the
local discovery smoke test. See [agent scenarios](tests/SCENARIOS.md) for the
interactive acceptance pass. Model behavior must be tested separately before
release. Name availability, final runtime policy, version, tagging and publishing
are pending maintainer approval. Both packages carry upload guards.

## License

MIT. Adapted from [AI Blueprint](https://github.com/aiblueprinthq/ai-blueprint)
by Brad Traversy. See [LICENSE](LICENSE) and [NOTICE.md](NOTICE.md) for the
original notice, source paths and changes.
