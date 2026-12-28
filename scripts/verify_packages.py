"""Exercise real offline installs and compare every file across distributions."""
import json
import os
import subprocess
import sys
import tarfile
import tempfile
import venv
import zipfile
from pathlib import Path

from build_payload import ROOT, NPM, PYTHON, generate, require


def run(*args, cwd=ROOT):
    proc = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    if proc.returncode:
        raise RuntimeError(f"{args} failed:\n{proc.stdout}\n{proc.stderr}")
    return proc.stdout


def inspect_archive(archive, payload):
    if archive.suffix == ".whl":
        with zipfile.ZipFile(archive) as package:
            members = {n: package.read(n) for n in package.namelist()}
    else:
        with tarfile.open(archive) as package:
            members = {m.name: package.extractfile(m).read() for m in package if m.isfile()}
    for name in ("LICENSE", "NOTICE.md", "README.md", "payload.json"):
        expected = payload if name == "payload.json" else (ROOT / name).read_bytes()
        matches = [v for k, v in members.items() if k.endswith("/" + name)]
        if name == "README.md" and archive.suffix == ".whl":
            require(any(expected in v for k, v in members.items() if k.endswith("/METADATA")),
                    "Missing wheel long description")
        else:
            require(matches == [expected], f"Wrong or absent {name} in {archive.name}")


def verify_install(command, repo, agent, files):
    repo.mkdir()
    run("git", "init", "-q", cwd=repo)
    args = [*command, "init", "--agent", agent]
    run(*args, "--dry-run", cwd=repo)
    require(set(repo.iterdir()) == {repo / ".git"}, "Preview changed files")
    run(*args, cwd=repo)
    run(*args, cwd=repo)
    actual = {p.relative_to(repo).as_posix(): p.read_bytes() for p in repo.rglob("*")
              if p.is_file() and ".git" not in p.relative_to(repo).parts}
    expected = {n: v.encode() for n, v in files.items()
                if not (agent == "claude" and n.startswith(".agents/"))
                and not (agent == "codex" and (n.startswith(".claude/") or n == "CLAUDE.md"))}
    require(actual == expected, f"Installation mismatch for {repo.name}")


def main():
    run(sys.executable, "scripts/build_payload.py", "--check")
    payload = generate().encode()
    files = json.loads(payload)["files"]
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp).resolve()
        run("npm", "pack", "--dry-run", "--offline", cwd=NPM)
        npm_name = json.loads(run("npm", "pack", "--json", "--offline",
                                  "--pack-destination", work, cwd=NPM))[0]["filename"]
        run(sys.executable, "-m", "build", "--no-isolation", "--outdir", work, cwd=PYTHON)
        wheel, = work.glob("*.whl")
        source, = work.glob("*.tar.gz")
        run(sys.executable, "-m", "twine", "check", "--strict", wheel, source)
        artifacts = [work / npm_name, wheel, source]
        for artifact in artifacts:
            inspect_archive(artifact, payload)
            print("Checked", artifact.name, flush=True)
        run("npm", "install", "--prefix", work / "npm", "--offline", "--ignore-scripts",
            "--no-audit", "--no-fund", work / npm_name, cwd=work)
        env = work / "venv"
        venv.create(env, with_pip=True)
        run(env / "bin/python", "-I", "-m", "pip", "install", "--no-index", "--no-deps", wheel,
            cwd=work)
        os.environ.pop("PYTHONPATH", None)
        for agent in ("codex", "claude", "both"):
            verify_install([work / "npm/node_modules/.bin/codeflow"], work / f"node-{agent}", agent, files)
            verify_install([env / "bin/codeflow"], work / f"python-{agent}", agent, files)
            print(f"Verified npm and wheel parity for {agent}.", flush=True)
        for artifact in artifacts:
            (dist / artifact.name).write_bytes(artifact.read_bytes())


if __name__ == "__main__":
    main()
