"""Query local skill inventories, with isolated configuration and no model turn."""
import json
import os
import subprocess
import tempfile
import threading
from pathlib import Path

from build_payload import ROOT, SKILLS


def query(command, messages, repo, env, expected):
    with subprocess.Popen(command, cwd=repo, env={**os.environ, **env}, text=True,
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as proc:
        timer = threading.Timer(25, proc.kill)
        timer.start()
        try:
            for msg in messages:
                proc.stdin.write(json.dumps(msg) + "\n")
            proc.stdin.flush()
            for line in proc.stdout:
                reply = json.loads(line)
                if expected(reply):
                    return reply
            raise RuntimeError(f"No discovery response from {command[0]}")
        finally:
            proc.stdin.close()
            try:
                proc.wait(timeout=3)
            except subprocess.TimeoutExpired:
                proc.kill()
            timer.cancel()


def check(agent, names):
    missing = set(SKILLS) - set(names)
    if missing:
        raise RuntimeError(f"{agent} missing {sorted(missing)}")
    print(f"{agent} discovered all {len(SKILLS)} skills.")


def main():
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp).resolve()
        repo = folder / "example"
        subprocess.run(["git", "init", "-q", str(repo)], check=True)
        subprocess.run(["node", ROOT / "installers/npm/cli.mjs", "init"], cwd=repo,
                       check=True, stdout=subprocess.DEVNULL)
        for name in ("codex", "claude"):
            (folder / name).mkdir()
        codex = query(["codex", "app-server"], [
            {"id": 1, "method": "initialize", "params": {
                "clientInfo": {"name": "codeflow", "version": "0"}}},
            {"method": "initialized"},
            {"id": 2, "method": "skills/list", "params": {"forceReload": True}},
        ], repo, {"CODEX_HOME": str(folder / "codex")}, lambda r: r.get("id") == 2)
        data = codex["result"]["data"][0]
        if data["errors"]:
            raise RuntimeError(data["errors"])
        check("Codex", [s["name"] for s in data["skills"]
                        if s.get("enabled", True) and Path(s["path"]).is_relative_to(repo)])
        claude = query(["claude", "-p", "--input-format", "stream-json", "--output-format",
                        "stream-json", "--verbose", "--no-session-persistence"], [
            {"type": "control_request", "request_id": "1", "request": {"subtype": "initialize"}},
        ], repo, {"CLAUDE_CONFIG_DIR": str(folder / "claude"),
                  "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1"},
            lambda r: r.get("type") == "control_response")
        check("Claude Code", [c["name"] for c in claude["response"]["response"]["commands"]])


if __name__ == "__main__":
    main()
