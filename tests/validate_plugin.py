#!/usr/bin/env python3
"""Validate the Workflow Manager repository and installable plugin package."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
GITHUB_APP_ID = "connector_76869538009648d5b282a4bb21c3d157"
REQUIRED_SECTIONS = (
    "Identity and purpose", "Activation", "Inputs", "Dependencies",
    "Procedure", "Constraints", "Validation", "Completion",
)


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    plugin = root / "plugin"
    manifest_path = plugin / "plugin.json"
    if not manifest_path.is_file():
        return ["Missing plugin/plugin.json"]
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"Invalid plugin/plugin.json: {exc}"]

    if manifest.get("$schema") != SCHEMA:
        errors.append("plugin.json has an unexpected Agent Plugins schema")
    if manifest.get("name") != "workflow-manager":
        errors.append("plugin.json name must be workflow-manager")
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(manifest.get("version", ""))):
        errors.append("plugin.json version must be semantic versioning")

    openai = manifest.get("extensions", {}).get("com.openai", {})
    interface = openai.get("interface", {})
    for key in ("displayName", "shortDescription", "longDescription", "developerName", "category"):
        if not isinstance(interface.get(key), str) or not interface[key].strip():
            errors.append(f"plugin.json interface is missing nonblank {key}")
    if len(interface.get("shortDescription", "")) > 30:
        errors.append("plugin.json shortDescription must be at most 30 characters")
    if interface.get("category") != "Productivity":
        errors.append("plugin.json category must be Productivity")
    if openai.get("apps") != "./.app.json":
        errors.append("plugin.json must reference .app.json through extensions.com.openai.apps")

    app_path = plugin / ".app.json"
    try:
        app_data = json.loads(app_path.read_text(encoding="utf-8"))
        app_ids = [v.get("id") for v in app_data.get("apps", {}).values() if isinstance(v, dict)]
        if GITHUB_APP_ID not in app_ids:
            errors.append("GitHub app ID does not match the verified connected app")
    except (OSError, json.JSONDecodeError, AttributeError) as exc:
        errors.append(f"Invalid plugin/.app.json: {exc}")

    agent_path = plugin / "agents" / "openai.yaml"
    if not agent_path.is_file():
        errors.append("Missing plugin/agents/openai.yaml")
    else:
        agent = agent_path.read_text(encoding="utf-8")
        for needle in ("display_name: Workflow Manager", "short_description:", "allow_implicit_invocation: true"):
            if needle not in agent:
                errors.append(f"agents/openai.yaml must include {needle}")

    skills_root = plugin / "skills"
    skill_dirs = sorted(p for p in skills_root.iterdir() if p.is_dir()) if skills_root.is_dir() else []
    if not skill_dirs:
        errors.append("No workflow skills found under plugin/skills")

    names: dict[str, Path] = {}
    for directory in skill_dirs:
        path = directory / "SKILL.md"
        if not path.is_file():
            errors.append(f"Missing SKILL.md in {directory.relative_to(root)}")
            continue
        content = path.read_text(encoding="utf-8")
        if not content.startswith("---\n") or "\n---\n" not in content[4:]:
            errors.append(f"Missing YAML frontmatter in {path.relative_to(root)}")
            continue
        metadata = content[4:content.find("\n---\n", 4)]
        name_match = re.search(r"^name:\s*([a-z0-9][a-z0-9-]*)\s*$", metadata, re.M)
        desc_match = re.search(r"^description:\s*(.+)$", metadata, re.M)
        name = name_match.group(1) if name_match else None
        if not name:
            errors.append(f"Missing or invalid skill name in {path.relative_to(root)}")
        if not desc_match or not desc_match.group(1).strip():
            errors.append(f"Missing skill description in {path.relative_to(root)}")
        if name:
            if name in names:
                errors.append(f"Duplicate skill name {name!r}: {names[name]} and {path}")
            names[name] = path
            if name != directory.name:
                errors.append(f"Skill name {name!r} must match directory {directory.name!r}")
        for section in REQUIRED_SECTIONS:
            if not re.search(r"^##\s+" + re.escape(section) + r"\s*$", content, re.M):
                errors.append(f"Missing required section {section!r} in {path.relative_to(root)}")

    for required in ("REGISTRY.md", "WORKFLOW_CONTRACT.md", "SHARED_RULES.md"):
        if not (root / "core" / required).is_file():
            errors.append(f"Missing core/{required}")

    registry_path = root / "core" / "REGISTRY.md"
    if registry_path.is_file():
        registry = registry_path.read_text(encoding="utf-8")
        registered: set[str] = set()
        for line in registry.splitlines():
            if not line.startswith("|") or "Skill path" in line or line.startswith("|---"):
                continue
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if len(cells) < 2 or not cells[1].endswith("/SKILL.md"):
                continue
            rel = cells[1]
            registered.add(rel.split("/", 1)[0])
            if not (skills_root / rel).is_file():
                errors.append(f"Registry path does not exist: plugin/skills/{rel}")
        for directory in skill_dirs:
            if directory.name not in registered:
                errors.append(f"Skill is missing from core/REGISTRY.md: {directory.name}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors = validate(args.root)
    if errors:
        print("Workflow Manager validation FAILED:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Workflow Manager validation PASSED: manifest, app binding, skills, module contract and registry are structurally valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
