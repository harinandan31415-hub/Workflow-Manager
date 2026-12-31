from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "plugin" / "skills" / "file-transfer" / "SKILL.md"
REFERENCE = ROOT / "plugin" / "skills" / "file-transfer" / "references" / "native-pdf-handoff.md"
MATRIX = ROOT / "tests" / "activation-matrix.md"


class NativePdfHandoffContractTests(unittest.TestCase):
    def test_file_transfer_skill_routes_pdf_reads_to_reference(self) -> None:
        skill = SKILL.read_text(encoding="utf-8")
        self.assertIn("references/native-pdf-handoff.md", skill)
        self.assertIn("without manual chat attachment", skill)
        self.assertIn("Files Library", skill)

    def test_reference_requires_every_runtime_capability(self) -> None:
        reference = REFERENCE.read_text(encoding="utf-8")
        for required in (
            "Capability gate",
            "binary-safe content",
            "temporary PDF",
            "Files Library",
            "native page reader",
        ):
            with self.subTest(required=required):
                self.assertIn(required, reference)

    def test_reference_never_guesses_paths_or_routes_large_base64(self) -> None:
        reference = REFERENCE.read_text(encoding="utf-8")
        self.assertIn("Never guess a filename", reference)
        self.assertIn("Do not route large Base64 payloads", reference)
        self.assertIn("Contents: read permission", reference)

    def test_reference_preserves_source_and_cleans_temporary_copies(self) -> None:
        reference = REFERENCE.read_text(encoding="utf-8")
        self.assertIn("Preserve the GitHub original", reference)
        self.assertIn("delete the temporary Library folder/file", reference)
        self.assertIn("SHA-256", reference)
        self.assertIn("The Files service may reserialize the PDF", reference)

    def test_activation_matrix_covers_native_pdf_reading(self) -> None:
        matrix = MATRIX.read_text(encoding="utf-8")
        self.assertIn("Native PDF reading", matrix)
        self.assertIn("If a required capability is unavailable", matrix)


if __name__ == "__main__":
    unittest.main()
