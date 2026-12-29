# Attribution

Codeflow adapts the workflow structure and prompt guidance of
[AI Blueprint](https://github.com/aiblueprinthq/ai-blueprint) under the MIT
license. Its original notice follows below. The following paths are relative
to the upstream [.agents/skills](https://github.com/aiblueprinthq/ai-blueprint/tree/main/.agents/skills)
directory. Each skill source is its SKILL.md.

| Codeflow | AI Blueprint sources | Adaptation |
| --- | --- | --- |
| onboard | onboard | Reviewed scaffold commit, review timing, visibility and agent setup |
| intent | discovery, overview | Developer-written product plan and scope review |
| design | feature, feature/reference/spec-check.md | Developer-led architecture review |
| plan | overview | Review of draft implementation order and dependencies |
| feature | feature, feature/reference/spec-check.md | Status, design revisions and direct improvement links |
| build | implement | Per-step ownership and one feature branch |
| test | tests, tests/reference/unit.md, tests/reference/browser.md, check, check/reference/verify.md | Four scopes and criterion evidence |
| audit | audit | Findings and retest links in the feature |
| complete | complete, complete/reference/completion-recovery.md | Recoverable squash or fast-forward and improvement history |
| adopt | adopt | Approved existing capability inventory |
| explore | explore | Read-only discussion |
| prototype | prototype | Developer-directed mockups with UX-only feedback |
| workflow-status | blueprint-status | Read-only roadmap and evidence reconciliation |

The planning templates adapt the structure of upstream `blueprint/project-plan.md`
and `blueprint/build-plan.md`. The entry templates adapt the shared instruction
pattern in upstream AGENTS.md.
Codeflow uses its own records and installers. No upstream runtime is required.

MIT License

Copyright (c) 2026 Brad Traversy

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
