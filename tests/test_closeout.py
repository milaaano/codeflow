"""Rehearse the documented Git operations. No model or real worktree involved."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.build_payload import ROOT


class CloseoutTests(unittest.TestCase):
    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo, text=True).strip()

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name).resolve()
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "Codeflow fixture")
        self.git("config", "commit.gpgsign", "false")
        self.git("config", "core.hooksPath", str(self.repo / "no-hooks"))
        subprocess.run(["node", ROOT / "installers/npm/cli.mjs", "init", "--agent", "codex"],
                       cwd=self.repo, stdout=subprocess.DEVNULL, check=True)
        shutil.copy(ROOT / "tests/fixtures/basket.py", self.repo)
        self.project = self.repo / "workflow/project.md"
        self.project.write_text("# Basket\n\n## Roadmap\n01-empty planned\n02-negative planned\n")
        self.git("add", "basket.py", "AGENTS.md", ".agents", "workflow")
        self.git("commit", "-qm", "chore: fixture baseline")

    def test_two_cycles_and_resumed_squash(self):
        for feature, owner, condition, expected in [
            ("01-empty", "self", "not items", "{}"),
            ("02-negative", "delegate", "any(v < 0 for v in items.values())", "{'a': -1}"),
        ]:
            base = self.git("rev-parse", "HEAD")
            branch = f"feature/{feature}"
            record = self.repo / "workflow/features" / f"{feature}.md"
            record.parent.mkdir(exist_ok=True)
            record.write_text(f"# {feature}\nBase: {base}\nBranch: {branch}\n"
                              f"Owner: {owner}\nA1: Reject {expected} with ValueError.\n")
            self.project.write_text(self.project.read_text().replace(feature + " planned",
                                                                     feature + " active"))
            self.git("switch", "-qc", branch)
            test = self.repo / ("test_" + feature.split("-")[1] + ".py")
            test.write_text("import unittest\nfrom basket import total\n"
                            "class TestTotal(unittest.TestCase):\n"
                            "    def test_error(self):\n"
                            f"        self.assertRaises(ValueError, total, {expected})\n"
                            "        self.assertEqual(total({'a': 1}), 1)\n")

            def check():
                return subprocess.run([sys.executable, "-B", "-m", "unittest"], cwd=self.repo,
                                      text=True, capture_output=True)

            failure = check()
            self.assertIn("ValueError not raised", failure.stderr)
            source = self.repo / "basket.py"
            source.write_text(source.read_text().replace("    return sum",
                              f"    if {condition}:\n        raise ValueError\n    return sum"))
            result = check()
            self.assertEqual(result.returncode, 0, result.stderr)
            snapshot = self.git("hash-object", "basket.py", test.name)
            with record.open("a") as stream:
                stream.write(f"A1 fail → repaired → pass: python -B -m unittest\n"
                             f"Files: basket.py and {test.name}\n{snapshot}\n"
                             "Fixture review complete. Closed on branch.\n")
            self.project.write_text(self.project.read_text().replace(feature + " active",
                                                                     feature + " complete"))
            # Exercise isolation of an unrelated staged edit during the work commit.
            other = self.repo / "unrelated"
            other.write_text("local only")
            self.git("add", "unrelated")
            paths = ["basket.py", test.name, "workflow/project.md", f"workflow/features/{feature}.md"]
            self.git("add", "--", *paths)
            self.git("commit", "-qm", f"feat: {feature}", "--only", "--", *paths)
            self.assertEqual(self.git("diff", "--cached", "--name-only"), "unrelated")
            self.assertEqual(other.read_text(), "local only")
            # Simulate the fixture owner putting their unrelated change aside.
            self.git("restore", "--staged", "unrelated")
            other.unlink()
            work = self.git("rev-parse", branch)
            self.assertEqual(self.git("rev-parse", work + "^"), base)
            self.git("switch", "-q", "main")
            self.assertEqual(self.git("rev-parse", "main"), base)
            self.git("merge", "--squash", branch)
            # Resume here with just the staged squash and the on-disk record.
            reviewed = self.git("rev-parse", branch + "^{tree}")
            self.assertEqual(self.git("write-tree"), reviewed)
            self.assertEqual(self.git("show", f"{branch}:workflow/features/{feature}.md"),
                             record.read_text().strip())
            self.git("commit", "-qm", f"feat: {feature}")
            self.assertEqual(self.git("rev-parse", "HEAD^"), base)
            self.assertEqual(self.git("rev-parse", "HEAD^{tree}"), reviewed)
            self.assertEqual(self.git("rev-list", "--count", base + "..main"), "1")
            self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertEqual(self.git("rev-list", "--count", "main"), "3")
        self.assertEqual(self.project.read_text().count(" complete"), 2)
