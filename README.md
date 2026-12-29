# Codeflow

A repository-local development workflow for Codex and Claude Code. Write a
project plan in your own words, review a technical checklist in implementation
order, then choose who writes each feature or step. A new session can resume
from the same Markdown records.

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
2. Write **`workflow/project-plan.md`** yourself. Describe the problem, who
   has it and what the first release should do. Use the prompts or your own
   format. Codeflow reads this file and asks about gaps in chat.
3. Run `$intent` or `/intent`. Review the proposed **`workflow/build-plan.md`**
   or start it with your own bullets. Approve a technical checklist with stable
   IDs and prerequisites in implementation order. For example, a short link
   service might start with these features.

   ```md
   - [ ] 01-create-link — Validate a URL, save it and return a short code.
   - [ ] 02-redirect — Look up a code and redirect the visitor. Depends on 01-create-link.
   ```

4. Use `design project` for shared decisions when needed. Run `design feature`
   to select the next ready item or supply an ID. Approved design marks the
   item active and links its spec. `complete` checks it off. Use `workflow-status`
   to see progress and whether completed changes have landed.

`workflow/project.md` stores settings, engineering findings and decisions.
The build plan keeps the feature order. Details of each implementation step,
test and review live in `workflow/features/<id>.md`.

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
- Repeating init skips identical assets and preserves both plans and project context.
  Feature history, prototypes and unrelated files stay untouched. For other
  managed differences, init stops before writing. Install into a separate empty
  directory, compare the reported paths and reconcile them manually.
- Use a trusted target and avoid concurrent writers. Preflight refuses symlinks
  and incompatible destinations. Exclusive creation and read-back catch errors.
  Installs are not atomic across files. After an I/O failure inspect the target
  and rerun preview. On systems with symlinked ancestors use a physical path.

## Commands

| Codex | Claude Code | Hand-off |
| --- | --- | --- |
| `$onboard` | `/onboard` | Choose setup preferences and review the scaffold and instructions. |
| `$intent` | `/intent` | Turn your project plan into a reviewed build plan. |
| `$adopt` | `/adopt` | Inventory shipped behavior and review the remaining build plan. |
| `$design project` | `/design project` | Record shared architectural contracts and reasons. |
| `$design feature 01-search` | `/design feature 01-search` | Approve one spec, branch, steps and acceptance criteria. |
| `$build` | `/build` | Choose self or delegate per feature or step and implement on its branch. |
| `$test` | `/test` | Author tests, run them and record observed outcomes by criterion. |
| `$audit` | `/audit` | Inspect the actual change, report blockers and recheck fixes. |
| `$complete` | `/complete` | Check evidence, update records, review the commit and land with approval. |
| `$explore` | `/explore` | Discuss a repository question without changes. |
| `$prototype` | `/prototype` | Create disposable mockups under `prototypes/` from your direction. |
| `$workflow-status` | `/workflow-status` | Read progress, Git state, missing evidence and the next action. |

`design` has two modes within one skill. Invoke each stage separately.
There is one active feature per checkout.

```text
onboard → write project plan → intent → review build plan
                                             ↓
design project (when needed) ←────────── approval
  ↓
design feature → build → test → audit → complete
                 ↑       │      │
                 └───────┴──────┘ fixes, then retest and re-review
```

On a fresh scaffold with no commits, `onboard` offers a local first commit
of reviewed application files. You can decline and still review the setup diff.
It records the stack, conventions and available commands in the Engineering
section of `workflow/project.md` and updates agent guidance after approval.
It can replace a verified, unchanged copy of Codeflow's README with a short
project introduction. Setup edits stay uncommitted for review before `intent`.

For example, propose how retries should behave in `$design feature 02-retry`.
After approving the spec, invoke `$build` and choose **self** for storage and
**delegate** for the handler. `build` hands you the storage step and waits.
Resume `build` after your edits. Both paths use the same
`workflow/features/02-retry.md`. An important new contract reopens `design`.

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
