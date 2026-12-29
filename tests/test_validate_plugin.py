import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validate_plugin import validate

SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
APP_ID = "connector_76869538009648d5b282a4bb21c3d157"


def make_repository(root: Path) -> None:
    plugin = root / "plugin"
    skill = plugin / "skills" / "sample-workflow"
    skill.mkdir(parents=True)
    (plugin / "agents").mkdir()
    (root / "core").mkdir()
    manifest = {
        "$schema": SCHEMA,
        "name": "workflow-manager",
        "version": "0.1.0",
        "extensions": {"com.openai": {
            "interface": {
                "displayName": "Workflow Manager",
                "shortDescription": "Reusable workflows",
                "longDescription": "Test package",
                "developerName": "Workflow Manager",
                "category": "Productivity",
                "capabilities": []
            },
            "apps": "./.app.json"
        }}
    }
    (plugin / "plugin.json").write_text(json.dumps(manifest), encoding="utf-8")
    (plugin / ".app.json").write_text(json.dumps({"apps": {"github": {"id": APP_ID}}}), encoding="utf-8")
    (plugin / "agents" / "openai.yaml").write_text(
        "interface:\n  display_name: Workflow Manager\n  short_description: Reusable workflows\n"
        "policy:\n  allow_implicit_invocation: true\n", encoding="utf-8"
    )
    sections = "\n".join(f"## {name}\nTest content.\n" for name in (
        "Identity and purpose", "Activation", "Inputs", "Dependencies",
        "Procedure", "Constraints", "Validation", "Completion"
    ))
    (skill / "SKILL.md").write_text(
        "---\nname: sample-workflow\ndescription: Use for sample workflow requests.\n---\n\n"
        "# Sample Workflow\n\n" + sections, encoding="utf-8"
    )
    (root / "core" / "REGISTRY.md").write_text(
        "| Module | Skill path |\n|---|---|\n| Sample | sample-workflow/SKILL.md |\n", encoding="utf-8"
    )
    (root / "core" / "WORKFLOW_CONTRACT.md").write_text("# Contract\n", encoding="utf-8")
    (root / "core" / "SHARED_RULES.md").write_text("# Rules\n", encoding="utf-8")


class PluginValidationTests(unittest.TestCase):
    def test_valid_minimal_repository_has_no_errors(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            make_repository(root)
            self.assertEqual(validate(root), [])

    def test_missing_manifest_is_reported(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertIn("Missing plugin/plugin.json", validate(Path(directory)))

    def test_duplicate_skill_names_are_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            make_repository(root)
            duplicate = root / "plugin" / "skills" / "second-workflow"
            duplicate.mkdir()
            source = root / "plugin" / "skills" / "sample-workflow" / "SKILL.md"
            (duplicate / "SKILL.md").write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
            self.assertTrue(any("Duplicate skill name" in error for error in validate(root)))

    def test_registry_path_must_resolve_to_a_skill(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            make_repository(root)
            (root / "core" / "REGISTRY.md").write_text(
                "| Missing | absent-module/SKILL.md |\n", encoding="utf-8"
            )
            self.assertTrue(any("Registry path does not exist" in error for error in validate(root)))

    def test_github_app_binding_must_match_verified_connector(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            make_repository(root)
            (root / "plugin" / ".app.json").write_text(
                json.dumps({"apps": {"github": {"id": "connector_invalid"}}}), encoding="utf-8"
            )
            self.assertTrue(any("GitHub app ID does not match" in error for error in validate(root)))


if __name__ == "__main__":
    unittest.main()
