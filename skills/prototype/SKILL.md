---
name: prototype
description: Create disposable static mockups under the developer's visual direction.
---

# prototype

Invoke `{{prefix}}prototype <name>` explicitly. Follow `workflow/guide.md` and read
`workflow/project.md` first.

## Agree on direction

Available before or during feature design. Read any existing visual requirements and
approved references. Ask the developer for missing screens, tasks, layout,
typography, imagery, color and styling choices. The developer owns aesthetics.
Offer only UX improvements tied to usability, legibility, interaction, flow
or accessibility. Explain the specific friction. Wait for agreement on any
proposed change. Confirm the screen list and visual direction before creating.

## Mock and review

Use a safe single directory name under `prototypes/<name>/`. Preserve previous
approved versions. Use static HTML and CSS, optional shared theme tokens and
minimal local interaction code. Use fictional data, no external actions or
application integrations. Keep all edits inside the mockup area. Verify the
agreed states and navigation at relevant viewport sizes when possible. Report
what was and was not inspected. Ask for feedback, iterating only on agreed
changes. Supply the exact approved path and revision for `{{prefix}}feature <id>` to
reference. Approval of a mockup does not authorize production changes.
