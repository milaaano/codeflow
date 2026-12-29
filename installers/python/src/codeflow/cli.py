"""Install the packaged Codeflow skills without replacing project work."""
import argparse
import json
import os
import stat
import sys
from importlib.resources import files
from pathlib import Path


def inspect(path, directory=False):
    try:
        mode = path.lstat().st_mode
    except FileNotFoundError:
        return False
    if stat.S_ISLNK(mode):
        raise ValueError(f"Refusing symbolic link: {path}")
    if not (stat.S_ISDIR(mode) if directory else stat.S_ISREG(mode)):
        raise ValueError(f"Incompatible path: {path}")
    return True


def check_parents(path):
    for parent in reversed(path.parents):
        inspect(parent, directory=True)


def keeps_workflow_local(root):
    path = root / "workflow/project.md"
    check_parents(path)
    return inspect(path) and b"- Workflow visibility: local" in path.read_bytes().splitlines()


def plan(root, payload, agent, merge):
    for name, content in payload["files"].items():
        if agent == "codex" and (name.startswith(".claude/") or name == "CLAUDE.md"):
            continue
        if agent == "claude" and name.startswith(".agents/"):
            continue
        path = root / name
        if not path.is_relative_to(root) or ".." in path.parts:
            raise ValueError(f"Invalid destination: {name}")
        check_parents(path)
        old = path.read_bytes() if inspect(path) else None
        new = content.encode()
        if name == "AGENTS.md" and keeps_workflow_local(root):
            # Keep private workflow paths out of the shared project instructions.
            if old is None:
                action, new = "create", b"# Project guidance\n"
            else:
                action, new = "preserve", old
        elif old is None:
            action = "create"
        elif old == new:
            action = "same"
        elif name in ("AGENTS.md", "CLAUDE.md"):
            current = old.decode().replace("\r\n", "\n")
            if "\n" + content in "\n" + current.rstrip("\n") + "\n":
                action, new = "integrated", old
            elif merge:
                if path.lstat().st_nlink != 1:
                    raise ValueError(f"Refusing to append to hard link: {path}")
                action, new = "append", old + b"\n\n" + new
            else:
                action = "conflict"
                print(f"Proposed addition to {name}:\n{content}")
        elif name in ("workflow/project.md", "workflow/project-plan.md", "workflow/architecture.md",
                      "workflow/build-plan.md", "workflow/history.md"):
            action, new = "preserve", old
        else:
            action = "conflict"
        yield action, path, old, new


def install(args):
    root = args.target.expanduser().absolute()
    if ".." in root.parts:
        # Check ancestors before normalization so a link cannot hide behind '..'.
        check_parents(root / "_")
        root = Path(os.path.abspath(root))
    payload = json.loads(files("codeflow").joinpath("payload.json").read_text(encoding="utf-8"))
    actions = list(plan(root, payload, args.agent, args.merge_instructions))
    for action, path, _, _ in actions:
        print(f"{action} {path.relative_to(root)}")
    if any(a == "conflict" for a, *_ in actions):
        print("No changes. Review conflicts against a fresh temporary install. "
              "Use --merge-instructions to approve appending only entry instructions.",
              file=sys.stderr)
        return 1
    if args.dry_run:
        print(f"Preview only. No changes in {root}")
        return 0
    for action, path, old, new in actions:
        if action not in ("create", "append"):
            continue
        check_parents(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        if action == "create":
            with path.open("xb") as stream:
                stream.write(new)
        else:
            inspect(path)
            fd = os.open(path, os.O_RDWR | getattr(os, "O_NOFOLLOW", 0))
            with os.fdopen(fd, "r+b") as stream:
                if os.fstat(fd).st_nlink != 1 or stream.read() != old:
                    raise ValueError(f"File changed during install: {path}")
                stream.write(new[len(old):])
    for _, path, _, new in actions:
        check_parents(path)
        if not inspect(path) or path.read_bytes() != new:
            raise ValueError(f"Verification failed: {path}")
    print(f"Verified Codeflow {payload['version']} in {root}")
    if args.agent != "claude":
        print("Codex: $onboard (new) or $adopt (existing)")
    if args.agent != "codex":
        print("Claude Code: /onboard (new) or /adopt (existing)")
    print("Draft each plan before review. Run intent, design project, plan build, then feature <id>.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["init"])
    parser.add_argument("target", type=Path, nargs="?", default=Path.cwd())
    parser.add_argument("--agent", choices=["codex", "claude", "both"], default="both")
    parser.add_argument("--dry-run", action="store_true", help="Preview without writing")
    parser.add_argument("--merge-instructions", action="store_true",
                        help="Approve appending guidance to existing AGENTS.md or CLAUDE.md")
    try:
        return install(parser.parse_intermixed_args())
    except (OSError, ValueError) as exc:
        print(f"codeflow: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
