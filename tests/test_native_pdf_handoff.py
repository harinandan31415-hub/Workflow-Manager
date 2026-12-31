from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "plugin" / "skills" / "file-transfer" / "SKILL.md"
REFERENCE = ROOT / "plugin" / "skills" / "file-transfer" / "references" / "native-pdf-handoff.md"
PDF_SKILL = ROOT / "plugin" / "skills" / "pdf-reader" / "SKILL.md"
MATRIX = ROOT / "tests" / "activation-matrix.md"


class NativePdfHandoffContractTests(unittest.TestCase):
    def test_file_transfer_routes_pdf_content_to_pdf_reader(self) -> None:
        skill = SKILL.read_text(encoding="utf-8")
        self.assertIn("plugin/skills/pdf-reader/SKILL.md", skill)
        self.assertIn("PDF Reader", skill)
        self.assertIn("does not require FileSystem MCP or assume Files Library import", skill)

    def test_pdf_reader_requires_existing_github_and_in_memory_execution(self) -> None:
        skill = PDF_SKILL.read_text(encoding="utf-8")
        self.assertIn("Existing connected GitHub app", skill)
        self.assertIn("in memory", skill)
        self.assertIn("fetch_file", skill)
        dependencies = skill.split("## Dependencies", 1)[1].split("## Procedure", 1)[0]
        self.assertIn("No FileSystem MCP", dependencies)

    def test_reference_documents_verified_seven_page_fixture(self) -> None:
        reference = REFERENCE.read_text(encoding="utf-8")
        for required in (
            "Verified connector facts",
            "382,839 bytes",
            "%PDF-1.4",
            "seven page objects",
            "all seven pages",
            "visual",
            "not yet been verified",
        ):
            with self.subTest(required=required):
                self.assertIn(required, reference)

    def test_reference_does_not_require_files_import_or_filesystem_mcp(self) -> None:
        reference = REFERENCE.read_text(encoding="utf-8")
        self.assertIn("does not require", reference)
        self.assertIn("FileSystem MCP", reference)
        self.assertNotIn("programmatic Files Library import", reference)

    def test_reference_never_routes_base64_through_conversation(self) -> None:
        reference = REFERENCE.read_text(encoding="utf-8")
        self.assertIn("Never print, log, stream or return the Base64 payload", reference)

    def test_activation_matrix_covers_staged_and_visual_pdf_reading(self) -> None:
        matrix = MATRIX.read_text(encoding="utf-8")
        self.assertIn("Staged PDF reading", matrix)
        self.assertIn("Staged PDF visual review", matrix)
        self.assertIn("FileSystem MCP", matrix)


if __name__ == "__main__":
    unittest.main()
