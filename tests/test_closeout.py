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
        project = self.repo / "workflow/project-plan.md"
        project.write_text("# Basket\n\nReject empty baskets and negative prices.\n")
        self.plan = self.repo / "workflow/build-plan.md"
        self.plan.write_text("# Build plan\n\n## Features\n\n"
                             "- [ ] 01-empty — Reject an empty basket.\n"
                             "- [ ] 02-negative — Reject negative prices.\n")
        self.git("add", "basket.py", "AGENTS.md", ".agents", "workflow")
        self.git("commit", "-qm", "chore: fixture baseline")

    def test_mixed_checkpoint_excludes_developer_work(self):
        self.git("switch", "-qc", "feature/01-empty")
        developer = self.repo / "basket.py"
        developer.write_text(developer.read_text() + "\n# Developer step\n")
        self.git("add", "--", developer.name)
        staged = self.git("diff", "--cached")
        developer.write_text(developer.read_text() + "# More work in progress\n")
        unstaged = self.git("diff")
        delegated = self.repo / "validation.py"
        delegated.write_text("def is_empty(items):\n    return not items\n")
        self.git("add", "--", delegated.name)
        self.git("commit", "-qm", "feat: check for empty items", "--only", "--", delegated.name)
        self.assertEqual(self.git("diff", "--name-only", "HEAD^", "HEAD"), delegated.name)
        self.assertEqual(self.git("diff", "--cached"), staged)
        self.assertEqual(self.git("diff"), unstaged)

    def test_local_plans_survive_checkpoint_and_squash(self):
        # Switch this disposable fixture to local workflow records.
        (self.repo / ".gitignore").write_text("/workflow/\n/.agents/\n")
        (self.repo / "AGENTS.md").write_text("# Basket development\n")
        self.git("rm", "-qr", "--cached", "--", "workflow", ".agents")
        self.git("add", ".gitignore", "AGENTS.md")
        self.git("commit", "-qm", "chore: keep workflow files local")
        base = self.git("rev-parse", "HEAD")
        self.git("switch", "-qc", "feature/01-empty")
        source = self.repo / "basket.py"
        source.write_text(source.read_text().replace("    return sum",
                          "    if not items:\n        raise ValueError\n    return sum"))
        self.git("commit", "-qm", "fix: reject empty baskets", "--only", "--", "basket.py")
        test = self.repo / "test_empty.py"
        test.write_text("import unittest\nfrom basket import total\n\n"
                        "class EmptyBasket(unittest.TestCase):\n"
                        "    def test_empty(self):\n"
                        "        self.assertRaises(ValueError, total, {})\n")
        self.git("add", "--", test.name)
        self.git("commit", "-qm", "test: cover empty baskets")
        self.plan.write_text(self.plan.read_text().replace("[ ] 01-empty", "[x] 01-empty"))
        tip = self.git("rev-parse", "HEAD")
        tree = self.git("rev-parse", "HEAD^{tree}")
        record = self.repo / "workflow/features/01-empty.md"
        record.parent.mkdir()
        record.write_text(f"Base: {base}\nWork tip: {tip}\nTree: {tree}\n")
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.git("switch", "-q", "main")
        self.git("merge", "--squash", "feature/01-empty")
        self.assertEqual(self.git("write-tree"), tree)
        self.git("commit", "-qm", "feat: validate empty baskets")
        self.assertEqual(self.git("rev-parse", "HEAD^"), base)
        self.assertEqual(self.git("rev-parse", "HEAD^{tree}"), tree)
        self.assertEqual(self.git("rev-list", "--count", base + ".." + tip), "2")
        self.assertEqual(self.git("rev-list", "--count", base + "..main"), "1")
        self.assertEqual(self.git("ls-files", "workflow", ".agents"), "")
        self.assertIn(tip, record.read_text())
        self.assertIn("[x] 01-empty", self.plan.read_text())

    def test_preserve_checkpoints_and_recover_after_cleanup(self):
        default = "trunk"
        self.git("branch", "-m", default)
        project = self.repo / "workflow/project.md"
        settings = project.read_text().replace("Merge method: pending", "Merge method: preserve")
        self.assertIn("Merge method: preserve", settings)
        project.write_text(settings)
        self.git("commit", "-qm", "chore: preserve feature commits", "--only", "--", "workflow/project.md")
        base = self.git("rev-parse", default)
        branch = "feature/01-empty"
        self.git("switch", "-qc", branch)
        source = self.repo / "basket.py"
        source.write_text(source.read_text().replace("    return sum",
                          "    if not items:\n        raise ValueError\n    return sum"))
        self.git("commit", "-qm", "fix: reject empty baskets", "--only", "--", "basket.py")
        checkpoint = self.git("rev-parse", "HEAD")
        self.plan.write_text(self.plan.read_text().replace("[ ] 01-empty", "[x] 01-empty"))
        path = "workflow/features/01-empty.md"
        record = self.repo / path
        record.parent.mkdir()
        record.write_text(f"Base: {base}\nCheckpoint: {checkpoint}\nMerge method: preserve\nClosed\n")
        self.git("add", "--", path, "workflow/build-plan.md")
        self.git("commit", "-qm", "docs: close empty basket feature")
        tip = self.git("rev-parse", branch)
        tree = self.git("rev-parse", tip + "^{tree}")
        self.git("switch", "-q", default)
        self.assertEqual(self.git("rev-parse", "HEAD"), base)
        self.git("merge-base", "--is-ancestor", base, tip)
        self.git("merge", "--ff-only", tip)
        self.assertEqual(self.git("rev-parse", default), tip)
        self.assertEqual(self.git("rev-parse", "HEAD^{tree}"), tree)
        self.assertEqual(self.git("rev-list", base + ".." + default).splitlines(), [tip, checkpoint])

        # Resume after branch deletion and later changes. Use the historical
        # feature record to identify the landing, even though HEAD has moved.
        self.git("branch", "-d", branch)
        self.git("commit", "--allow-empty", "-qm", "chore: later work")
        landing = self.git("log", "-1", "--format=%H", default, "--", path)
        self.assertEqual(landing, tip)
        self.git("merge-base", "--is-ancestor", landing, default)
        self.assertEqual(self.git("show", f"{landing}:{path}"), record.read_text().strip())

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
            link = f"[{feature}](features/{feature}.md)"
            self.plan.write_text(self.plan.read_text().replace(f"[ ] {feature}", f"[ ] active {link}"))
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
            self.plan.write_text(self.plan.read_text().replace(f"[ ] active {link}", f"[x] {link}"))
            # Exercise isolation of an unrelated staged edit during the work commit.
            other = self.repo / "unrelated"
            other.write_text("local only")
            self.git("add", "unrelated")
            paths = ["basket.py", test.name, "workflow/build-plan.md", f"workflow/features/{feature}.md"]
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
        self.assertEqual(self.plan.read_text().count("[x]"), 2)
        self.assertEqual(self.git("rev-list", "--count", "main", "--", "workflow/project-plan.md"), "1")
