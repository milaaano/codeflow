import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.build_payload import ROOT, NPM, PYTHON, SKILLS, generate


def tree(folder):
    return {p.relative_to(folder): p.read_bytes() for p in folder.rglob("*") if p.is_file()}


class PayloadTests(unittest.TestCase):
    def test_generated_copies_match_canonical_source(self):
        payload = generate().encode()
        self.assertEqual((NPM / "payload.json").read_bytes(), payload)
        self.assertEqual((PYTHON / "src/codeflow/payload.json").read_bytes(), payload)

    def test_planning_commands_and_worksheet_links(self):
        files = json.loads(generate())["files"]
        for adapter, prefix in ((".agents", "$"), (".claude", "/")):
            for invocation in ("intent", "design project", "plan build", "feature <id>"):
                skill = invocation.split()[0]
                body = files[f"{adapter}/skills/{skill}/SKILL.md"]
                self.assertIn(f"Invoke `{prefix}{invocation}`", body)
            for skill in SKILLS:
                self.assertNotIn(f"{prefix}design feature", files[f"{adapter}/skills/{skill}/SKILL.md"])
        status = files["workflow/project.md"]
        for name in ("project-plan", "architecture", "build-plan"):
            self.assertIn(f"]({name}.md) | — | Draft |", status)
        self.assertIn("](history.md)", status)

    def test_explicit_invocation_and_references(self):
        files = json.loads(generate())["files"]
        for name in SKILLS:
            codex = f".agents/skills/{name}/"
            claude = f".claude/skills/{name}/"
            metadata = files[codex + "agents/openai.yaml"]
            self.assertIn(f'  display_name: "{name}"\n', metadata)
            self.assertIn("allow_implicit_invocation: false", metadata)
            self.assertIn("disable-model-invocation: true", files[claude + "SKILL.md"])
            for folder, prefix in ((codex, "$"), (claude, "/")):
                text = files[folder + "SKILL.md"]
                self.assertIn(f"name: {name}\n", text)
                self.assertIn(f"Invoke `{prefix}{name}", text)
                if name == "test":
                    for mode in ("unit", "integration", "end-to-end", "browser"):
                        ref = f"references/{mode}.md"
                        self.assertIn(ref, text)
                        self.assertTrue(files[folder + ref])


class InstallerCases:
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.target = self.root / "repo with spaces"

    def invoke(self, *flags, success=True, target=None):
        args = [*self.command, "init", target or self.target, *flags]
        result = subprocess.run(args, cwd=self.root, capture_output=True, text=True,
                                env={**os.environ, "PYTHONPATH": str(PYTHON / "src")})
        self.assertEqual(result.returncode == 0, success, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result.stdout + result.stderr

    def test_preview_repeat_and_preserve(self):
        self.assertIn("create workflow/project.md", self.invoke("--dry-run"))
        self.assertFalse(self.target.exists())
        self.invoke()
        self.assertIn("same workflow/guide.md", self.invoke())
        for name in ("workflow/project.md", "workflow/project-plan.md", "workflow/build-plan.md",
                     "workflow/architecture.md", "workflow/history.md", "workflow/history/architecture-v1.md",
                     "workflow/features/01.md", "app.py", "prototypes/ui.html"):
            path = self.target / name
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_text("user data")
        before = tree(self.target)
        output = self.invoke()
        for name in ("project", "project-plan", "architecture", "build-plan", "history"):
            self.assertIn(f"preserve workflow/{name}.md", output)
        self.assertEqual(tree(self.target), before)

    def test_add_planning_files_to_legacy_project(self):
        workflow = self.target / "workflow"
        (workflow / "features").mkdir(parents=True)
        (workflow / "project.md").write_text(
            "Approval: approved\n## Architecture and decisions\nA-01 Use SQLite.\n"
        )
        (workflow / "build-plan.md").write_text("- [ ] active [01-cart](features/01-cart.md)\n")
        (workflow / "features/01-cart.md").write_text("Next stage: build\nAC-01 approved\n")
        before = tree(self.target)
        preview = self.invoke("--dry-run")
        self.assertEqual(tree(self.target), before)
        for name in ("architecture", "history"):
            self.assertIn(f"create workflow/{name}.md", preview)
        self.assertIn("design project, plan build, then feature <id>", self.invoke())
        for path, original in before.items():
            self.assertEqual((self.target / path).read_bytes(), original)
        self.assertNotIn("A-01", (workflow / "architecture.md").read_text())
        self.assertNotRegex((workflow / "history.md").read_text(), r"(?m)^## H-")
        self.assertIn("A-01", (workflow / "project.md").read_text())

    def test_setup_in_empty_folder_preserves_deferred_git_preferences(self):
        self.target.mkdir()
        self.invoke()
        self.assertFalse((self.target / ".git").exists())
        project = self.target / "workflow/project.md"
        settings = {
            "Default branch": "trunk",
            "Git setup": "deferred",
            "Merge method": "preserve",
            "AI commits": "single",
            "Implementation owner": "step",
            "Review timing": "every",
            "Workflow visibility": "tracked",
            "Coding tools": "both",
        }
        content = project.read_text()
        for key, value in settings.items():
            pending = f"- {key}: pending"
            self.assertIn(pending, content.splitlines())
            content = content.replace(pending, f"- {key}: {value}")
        project.write_text(content)
        self.assertIn("preserve workflow/project.md", self.invoke())
        self.assertEqual(project.read_text(), content)
        self.assertFalse((self.target / ".git").exists())

    def test_install_with_one_existing_plan(self):
        workflow = self.target / "workflow"
        workflow.mkdir(parents=True)
        project_plan = workflow / "project-plan.md"
        original = b"# Our project\r\n\r\nRequirements in my own words.\r\n"
        project_plan.write_bytes(original)
        self.invoke("--agent", "codex")
        self.invoke("--agent", "both")
        self.assertEqual(project_plan.read_bytes(), original)
        self.assertEqual((workflow / "build-plan.md").read_bytes(),
                         (ROOT / "templates/workflow/build-plan.md").read_bytes())

    def test_local_workflow_keeps_shared_guidance_public(self):
        self.invoke()
        project = self.target / "workflow/project.md"
        project.write_text(project.read_text().replace("Workflow visibility: pending",
                                                       "Workflow visibility: local"))
        guidance = self.target / "AGENTS.md"
        guidance.write_text("# Basket\n\nRun tests with python3 -m unittest.\n")
        before = tree(self.target)
        self.assertIn("preserve AGENTS.md", self.invoke("--merge-instructions"))
        self.assertEqual(tree(self.target), before)
        guidance.unlink()
        self.invoke()
        self.assertNotIn("workflow/", guidance.read_text())

    def test_agent_selection_and_expansion(self):
        output = self.invoke("--agent", "codex")
        self.assertIn("Codex: $onboard", output)
        self.assertTrue((self.target / ".agents/skills/onboard/SKILL.md").is_file())
        self.assertFalse((self.target / ".claude").exists())
        self.assertFalse((self.target / "CLAUDE.md").exists())
        self.invoke("--agent", "both")
        self.assertEqual(len(list(self.target.rglob("SKILL.md"))), 2 * len(SKILLS))
        other = self.root / "other"
        output = self.invoke("--agent", "claude", target=other)
        self.assertIn("Claude Code: /onboard", output)
        self.assertTrue((other / ".claude/skills/onboard/SKILL.md").is_file())
        self.assertFalse((other / ".agents").exists())
        self.assertTrue((other / "AGENTS.md").exists())
        self.assertEqual((other / "CLAUDE.md").read_text(), "@AGENTS.md\n")

    def test_invalid_agent(self):
        self.invoke("--agent", "unknown", success=False)
        self.assertFalse(self.target.exists())

    def test_reviewed_merge_is_additive_and_idempotent(self):
        self.target.mkdir()
        for name in ["AGENTS.md", "CLAUDE.md"]:
            (self.target / name).write_bytes(b"Local guidance\r\n")
        before = tree(self.target)
        for options in [[], ["--dry-run"]]:
            output = self.invoke(*options, success=False)
            self.assertIn("Proposed addition to AGENTS.md", output)
            self.assertIn("@AGENTS.md", output)
        self.invoke("--merge-instructions", "--dry-run")
        self.assertEqual(before, tree(self.target))
        self.invoke("--merge-instructions")
        after = tree(self.target)
        for name, data in before.items():
            self.assertTrue(after[name].startswith(data))
        self.invoke("--merge-instructions")
        self.invoke()
        self.assertEqual(after, tree(self.target))

    def test_conflict_prevents_partial_changes(self):
        (self.target / "workflow").mkdir(parents=True)
        (self.target / "workflow/guide.md").write_text("custom")
        (self.target / "AGENTS.md").write_text("mine")
        before = tree(self.target)
        self.assertIn("conflict workflow/guide.md", self.invoke("--merge-instructions", success=False))
        self.assertEqual(before, tree(self.target))

    def test_link_to_external_directory(self):
        self.target.mkdir()
        out = self.root / "external"
        out.mkdir()
        (self.target / "workflow").symlink_to(out, target_is_directory=True)
        self.assertIn("symbolic link", self.invoke(success=False))
        self.assertFalse(list(out.iterdir()))
        self.assertEqual(len(list(self.target.iterdir())), 1)

    def test_dangling_file_and_target_link(self):
        self.target.mkdir()
        (self.target / "CLAUDE.md").symlink_to(self.root / "absent")
        self.assertIn("symbolic link", self.invoke(success=False))
        self.assertFalse((self.root / "absent").exists())
        alias = self.root / "alias"
        alias.symlink_to(self.target, target_is_directory=True)
        self.assertIn("symbolic link", self.invoke(target=alias / "nested", success=False))
        self.assertFalse((self.target / "nested").exists())

    def test_hardlinked_instructions(self):
        self.target.mkdir()
        original = self.root / "other"
        original.write_text("keep")
        (self.target / "AGENTS.md").hardlink_to(original)
        self.assertIn("hard link", self.invoke("--merge-instructions", success=False))
        self.assertEqual(original.read_text(), "keep")
        self.assertFalse((self.target / ".agents").exists())

    def test_wrong_path_type(self):
        self.target.mkdir()
        (self.target / "workflow").write_text("file")
        self.assertIn("Incompatible", self.invoke(success=False))
        self.assertFalse((self.target / ".agents").exists())


class NodeTests(InstallerCases, unittest.TestCase):
    command = ["node", NPM / "cli.mjs"]


class PythonTests(InstallerCases, unittest.TestCase):
    command = [sys.executable, "-m", "codeflow.cli"]
