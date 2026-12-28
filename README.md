# Codeflow

A repository-local development workflow for Codex and Claude Code. You propose
the design, discuss its weaknesses and alternatives, then choose who writes
each step. The approved spec, tests, reviews and handoff live in Markdown in
your repository. A new session can pick up from the same files.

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
git init -b main "$target"
node installers/npm/cli.mjs init "$target" --dry-run
node installers/npm/cli.mjs init "$target"
echo "$target"
```

For an existing project set `target` to its root instead and skip `git init`.
The equivalent Python command after generation is:

```sh
PYTHONPATH=installers/python/src python3 -m codeflow.cli init "$target"
```

Open the target as a trusted project in your chosen agent. Start a fresh session
and explicitly invoke `$intent` in Codex or `/intent` in Claude Code. For an
existing application use `$adopt` or `/adopt`. The installer only copies files.
It never runs model requests, commits, or changes Git settings. Once installed,
the workflow needs no Codeflow process or registry connection.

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
- Repeating init skips identical assets and preserves a changed project record.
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
| `$intent` | `/intent` | Agree on a new project's purpose, scope and ordered roadmap. |
| `$adopt` | `/adopt` | Inventory existing behavior and gaps, then agree on a roadmap. |
| `$design project` | `/design project` | Record shared architectural contracts and reasons. |
| `$design feature 01-search` | `/design feature 01-search` | Approve one spec, branch, steps and acceptance criteria. |
| `$build` | `/build` | Choose self or delegate per feature or step and implement on its branch. |
| `$test` | `/test` | Author tests, run them and record observed outcomes by criterion. |
| `$audit` | `/audit` | Inspect the actual change, report blockers and recheck fixes. |
| `$complete` | `/complete` | Check evidence, update records, review the commit and land with approval. |
| `$explore` | `/explore` | Discuss a repository question without changes. |
| `$prototype` | `/prototype` | Create disposable mockups under `prototypes/` from your direction. |
| `$workflow-status` | `/workflow-status` | Read progress, Git state, missing evidence and the next action. |

Design has two modes within one skill. Invoke each stage separately.
There is one active feature per checkout.

```text
Intent or Adopt → Project Design when needed
                         ↓
Feature Design → Build → Test → Audit → Complete
                  ↑       │       │
                  └───────┴───────┘ fixes, then retest and re-review
```

For example, propose how retries should behave in `$design feature 02-retry`.
After approving the spec, invoke `$build` and choose **self** for storage and
**delegate** for the handler. Build hands you the storage step and waits.
Resume Build after your edits. Both paths use the same
`workflow/features/02-retry.md`. An important new contract reopens Design.

### Testing and evidence

Unscoped Test selects applicable modes. Add `unit`, `integration`, `e2e` or
`browser` to target one, for example `/test integration`. Unit and integration
checks exercise boundaries at different levels. E2E writes a repeatable
journey using the project's harness. Browser requires direct interaction with
an authorized development or test session, for example through Chrome DevTools
MCP. No browser connection is installed by Codeflow. Missing required evidence
stays unverified. Tests, reviews and requirements are linked to the examined
revision. Recheck affected evidence after changes.

### Git and recovery

Confirm the proposed Git defaults in your project. Review an optional initial
baseline. Build creates or resumes the exact agreed branch. Routine checkpoint
commits are off. Complete checks the evidence, asks to commit the reviewed
feature and separately asks to squash it onto the local default branch. Cleanup
and push need independent approval. Until the landing is verified, Status
reports it as pending. Invoke Complete again after an interruption to reconcile
history and resume. A changed base or unexpected staged edits require review.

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
