from __future__ import annotations

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PDF_SKILL = ROOT / "plugin" / "skills" / "pdf-reader" / "SKILL.md"
PDF_REFERENCE = ROOT / "plugin" / "skills" / "pdf-reader" / "references" / "reader-capabilities.md"
DISPATCHER = ROOT / "plugin" / "skills" / "workflow-manager" / "SKILL.md"
REGISTRY = ROOT / "core" / "REGISTRY.md"
PACKAGED_REGISTRY = ROOT / "plugin" / "skills" / "workflow-manager" / "references" / "workflow-registry.md"
FILE_TRANSFER = ROOT / "plugin" / "skills" / "file-transfer" / "SKILL.md"
MATRIX = ROOT / "tests" / "activation-matrix.md"
MANIFEST = ROOT / "plugin" / "plugin.json"


class PdfReaderWorkflowTests(unittest.TestCase):
    def test_pdf_reader_has_full_workflow_contract(self) -> None:
        skill = PDF_SKILL.read_text(encoding="utf-8")
        for section in (
            "## Identity and purpose",
            "## Activation",
            "## Inputs",
            "## Dependencies",
            "## Procedure",
            "## Constraints",
            "## Validation",
            "## Completion",
        ):
            with self.subTest(section=section):
                self.assertIn(section, skill)

    def test_runtime_capability_preflight_precedes_binary_fetch(self) -> None:
        skill = PDF_SKILL.read_text(encoding="utf-8")
        self.assertIn("## Runtime capability preflight", skill)
        preflight = skill.split("## Runtime capability preflight", 1)[1].split("## Procedure", 1)[0]
        procedure = skill.split("## Procedure", 1)[1].split("## Constraints", 1)[0]
        self.assertIn("same operation", preflight)
        self.assertIn("stop before fetching", preflight.lower())
        self.assertLess(procedure.lower().index("preflight"), procedure.index("fetch_file"))

    def test_pdf_reader_uses_existing_github_and_in_memory_processing(self) -> None:
        skill = PDF_SKILL.read_text(encoding="utf-8")
        for required in ("fetch_file", "Base64 encoding", "in memory", "%PDF-", "SHA-256", "page"):
            with self.subTest(required=required):
                self.assertIn(required, skill)
        dependencies = skill.split("## Dependencies", 1)[1].split("## Procedure", 1)[0]
        self.assertIn("No FileSystem MCP", dependencies)
        self.assertIn("Files Library import", dependencies)
        self.assertIn("is required or assumed", dependencies)

    def test_pdf_reader_does_not_expose_payload_or_execute_pdf_content(self) -> None:
        skill = PDF_SKILL.read_text(encoding="utf-8")
        for required in ("Never dump", "embedded JavaScript", "untrusted data", "Preserve the staging original"):
            with self.subTest(required=required):
                self.assertIn(required, skill)

    def test_module_is_registered_and_dispatched(self) -> None:
        registry = REGISTRY.read_text(encoding="utf-8")
        packaged = PACKAGED_REGISTRY.read_text(encoding="utf-8")
        dispatcher = DISPATCHER.read_text(encoding="utf-8")
        self.assertIn("PDF Reader", registry)
        self.assertIn("pdf-reader/SKILL.md", registry)
        self.assertIn("PDF Reader", packaged)
        self.assertIn("pdf-reader", dispatcher)
        self.assertIn("staged-PDF", dispatcher)

    def test_file_transfer_routes_without_filesystem_mcp(self) -> None:
        content = FILE_TRANSFER.read_text(encoding="utf-8")
        self.assertIn("plugin/skills/pdf-reader/SKILL.md", content)
        self.assertIn("does not require FileSystem MCP or assume Files Library import", content)

    def test_reference_records_real_fixture_and_unverified_visuals(self) -> None:
        content = PDF_REFERENCE.read_text(encoding="utf-8")
        for required in ("382839", "81a1bafac118765238ea1200c86d1b7cabe65413fdbc5dd1540336b7d65fb98c", "seven", "visual rendering"):
            with self.subTest(required=required):
                self.assertIn(required, content)

    def test_activation_matrix_covers_boundaries(self) -> None:
        content = MATRIX.read_text(encoding="utf-8")
        for required in ("Staged PDF reading", "Directly attached PDF", "FileSystem MCP", "visual review"):
            with self.subTest(required=required):
                self.assertIn(required, content)

    def test_manifest_version_changes_and_existing_prompts_are_preserved(self) -> None:
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual(manifest["version"], "0.3.1")
        prompts = manifest["extensions"]["com.openai"]["interface"]["defaultPrompt"]
        self.assertEqual(prompts, [
            "Help me choose and run a workflow.",
            "Let's continue with a project from GitHub.",
            "Archive this conversation for a project.",
            "Help me add a new workflow module.",
        ])
        self.assertIn("pdf-reader", manifest["keywords"])


if __name__ == "__main__":
    unittest.main()
