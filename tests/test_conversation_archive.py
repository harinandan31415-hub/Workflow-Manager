from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE_SKILL = ROOT / "plugin" / "skills" / "conversation-archive" / "SKILL.md"


class ConversationArchiveContractTests(unittest.TestCase):
    def test_rollover_steps_and_archive_location_are_documented(self):
        content = ARCHIVE_SKILL.read_text(encoding="utf-8")
        for required in (
            "Ctrl+P",
            "local PDFs folder",
            "local Python PDF-to-Markdown",
            "docs/chat-archives/",
            "main",
            "Markdown",
            "ChatGPT Project",
            "Let's continue with [project]",
            "Let's continue our work fast",
        ):
            with self.subTest(required=required):
                self.assertIn(required, content)

    def test_local_actions_and_protected_branches_are_explicit(self):
        content = ARCHIVE_SKILL.read_text(encoding="utf-8")
        for required in (
            "cannot press Ctrl+P",
            "local Python",
            "Merge Gems must remain on v1-next",
            "Scratch MCP on v5-next",
            "Never write to a branch prohibited",
            "historical records",
        ):
            with self.subTest(required=required):
                self.assertIn(required, content)

    def test_transcript_is_verified_before_being_reported_as_archived(self):
        content = ARCHIVE_SKILL.read_text(encoding="utf-8")
        self.assertIn("fetch the exact file", content)
        self.assertIn("verify its contents", content)


if __import__("__main__").__name__ == "__main__":
    unittest.main()
