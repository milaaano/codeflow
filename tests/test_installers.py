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

    def test_explicit_invocation_and_references(self):
        files = json.loads(generate())["files"]
        for name in SKILLS:
            codex = f".agents/skills/{name}/"
            claude = f".claude/skills/{name}/"
            self.assertIn("allow_implicit_invocation: false", files[codex + "agents/openai.yaml"])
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
        for name in ("workflow/project.md", "workflow/features/01.md", "app.py", "prototypes/ui.html"):
            path = self.target / name
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_text("user data")
        before = tree(self.target)
        self.assertIn("preserve workflow/project.md", self.invoke())
        self.assertEqual(tree(self.target), before)

    def test_agent_selection_and_expansion(self):
        self.invoke("--agent", "codex")
        self.assertFalse((self.target / ".claude").exists())
        self.assertFalse((self.target / "CLAUDE.md").exists())
        self.invoke("--agent", "both")
        self.assertEqual(len(list(self.target.rglob("SKILL.md"))), 20)
        other = self.root / "other"
        self.invoke("--agent", "claude", target=other)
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
