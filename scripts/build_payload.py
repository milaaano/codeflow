"""Generate both installers' resources from the same reviewed source files."""
import argparse
import json
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NPM = ROOT / "installers/npm"
PYTHON = ROOT / "installers/python"
SKILLS = "onboard intent design plan feature build test audit complete adopt explore prototype workflow-status".split()
REFERENCES = {"unit", "integration", "end-to-end", "browser"}
TEMPLATES = {
    "AGENTS.md", "CLAUDE.md", "workflow/project.md",
    "workflow/architecture.md", "workflow/history.md",
    "workflow/project-plan.md", "workflow/build-plan.md",
    "workflow/guide.md", "workflow/templates/feature.md",
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    data = path.read_text(encoding="utf-8")
    require(data.strip() and data.endswith("\n"), f"Empty or missing newline: {path}")
    return data


def generate():
    version = json.loads(read(NPM / "package.json"))["version"]
    require(version == tomllib.loads(read(PYTHON / "pyproject.toml"))["project"]["version"],
            "Installer versions differ")
    templates = ROOT / "templates"
    files = {p.relative_to(templates).as_posix(): read(p)
             for p in templates.rglob("*") if p.is_file()}
    require(files.keys() == TEMPLATES, "Unexpected template set")
    require(files["CLAUDE.md"].strip() == "@AGENTS.md", "Broken Claude import")
    for path in TEMPLATES - {"CLAUDE.md", "AGENTS.md"}:
        require(path in files["AGENTS.md"], f"Missing entry link: {path}")
    for path, headings in {
        "workflow/project-plan.md": ["Problem", "Users", "First release"],
        "workflow/architecture.md": ["System boundaries", "Data ownership", "Interfaces",
                                     "Decisions and trade-offs"],
        "workflow/build-plan.md": ["Features", "Tracking"],
        "workflow/project.md": ["Planning status", "Workflow preferences", "Engineering",
                                "Durable context from completed features"],
        "workflow/templates/feature.md": [
            "Status and next step", "Current behavior", "Design draft", "Approved design",
            "Implementation", "Decision history", "Tests and audit", "Completion",
        ],
    }.items():
        for heading in headings:
            require(f"## {heading}\n" in files[path], f"Missing {heading} in {path}")
    require(files["workflow/history.md"].startswith("# Planning history\n"), "Missing history title")
    for heading in ("Acceptance", "Revisions and rework", "Test evidence", "Audit"):
        require(f"### {heading}\n" in files["workflow/templates/feature.md"],
                f"Missing feature section: {heading}")
    for name in ("LICENSE", "NOTICE.md"):
        data = read(ROOT / name)
        require("Copyright (c) 2026 Brad Traversy" in data and
                "Permission is hereby granted" in data and "THE SOFTWARE IS PROVIDED" in data,
                f"Missing upstream license in {name}")
        files["workflow/" + name] = data
    files["workflow/VERSION"] = version + "\n"
    root = ROOT / "skills"
    expected = {f"{name}/SKILL.md" for name in SKILLS}
    expected.update(f"test/references/{ref}.md" for ref in REFERENCES)
    require({p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()}
            == expected, "Unexpected or missing skill files")
    for name in SKILLS:
        source = read(root / name / "SKILL.md")
        match = re.fullmatch(r"---\nname: ([a-z-]+)\ndescription: ([^\n:]+)\n---\n\n(.+)",
                             source, re.DOTALL)
        require(match and match[1] == name, f"Invalid skill metadata: {name}")
        body = match[3]
        require("{{prefix}}" + name in body and "workflow/guide.md" in body
                and "workflow/project.md" in body, f"Missing invocation or context: {name}")
        for other in re.findall(r"\{\{prefix\}\}([a-z-]+)", body):
            require(other in SKILLS, f"Unknown skill: {other}")
        refs = set(re.findall(r"\]\(([^)]+)\)", body))
        require(refs == ({f"references/{s}.md" for s in REFERENCES} if name == "test" else set()),
                f"Invalid references: {name}")
        for agent, prefix in ((".agents", "$"), (".claude", "/")):
            base = f"{agent}/skills/{name}/"
            header = f"---\nname: {name}\ndescription: {match[2]}\n"
            if agent == ".claude":
                header += "disable-model-invocation: true\n"
            else:
                files[base + "agents/openai.yaml"] = (
                    f'interface:\n  display_name: "{name}"\n'
                    "policy:\n  allow_implicit_invocation: false\n"
                )
            rendered = header + "---\n\n" + body.replace("{{prefix}}", prefix)
            require("{{" not in rendered, f"Unresolved token: {name}")
            files[base + "SKILL.md"] = rendered
            for ref in refs:
                files[base + ref] = read(root / name / ref)
    return json.dumps({"version": version, "files": files}, ensure_ascii=False,
                      indent=2, sort_keys=True) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail on stale generated resources")
    args = parser.parse_args()
    payload = generate()
    for package, assets in [(NPM, NPM), (PYTHON, PYTHON / "src/codeflow")]:
        outputs = {package / n: read(ROOT / n) for n in ("LICENSE", "NOTICE.md", "README.md")}
        outputs[assets / "payload.json"] = payload
        for path, data in outputs.items():
            if args.check:
                require(path.is_file() and read(path) == data, f"Stale resource: {path}")
            else:
                path.write_text(data, encoding="utf-8", newline="\n")
    print(f"Validated {len(SKILLS)} skills for Codex and Claude Code, both installers.")


if __name__ == "__main__":
    main()
