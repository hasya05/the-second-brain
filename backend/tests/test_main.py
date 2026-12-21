import hashlib
import tempfile
import unittest
from pathlib import Path

from backend.app.main import ResearchLibrary


class ResearchLibraryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.library_path = self.root / "library.json"
        self.library = ResearchLibrary(self.library_path)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_projects_and_papers_persist_and_search(self) -> None:
        self.library.register_project("Climate study", "Regional impacts")
        document = self.root / "paper.pdf"
        document.write_bytes(b"sample paper")
        paper = self.library.add_paper(
            "A Changing Climate",
            "A. Researcher",
            2024,
            category="climate",
            project_name="climate study",
            file_path=document,
        )

        self.assertEqual(paper["sha256"], hashlib.sha256(b"sample paper").hexdigest())
        self.assertEqual(paper["category"], "climate")
        reloaded = ResearchLibrary(self.library_path)
        self.assertEqual(len(reloaded.projects), 1)
        self.assertEqual(
            reloaded.search_papers(title="changing", author="RESEARCHER", year=2024),
            [paper],
        )

    def test_rejects_duplicate_filename_and_hash(self) -> None:
        first = self.root / "first.pdf"
        first.write_bytes(b"first paper")
        self.library.add_paper("First", "Author", 2020, file_path=first)

        same_filename = self.root / "other" / "first.pdf"
        same_filename.parent.mkdir()
        same_filename.write_bytes(b"different paper")
        with self.assertRaisesRegex(ValueError, "Duplicate filename"):
            self.library.add_paper(
                "Second", "Author", 2021, file_path=same_filename
            )

        same_content = self.root / "copy.pdf"
        same_content.write_bytes(b"first paper")
        with self.assertRaisesRegex(ValueError, "Duplicate file content"):
            self.library.add_paper(
                "Third", "Author", 2022, file_path=same_content
            )

    def test_rejects_unregistered_project(self) -> None:
        with self.assertRaisesRegex(ValueError, "is not registered"):
            self.library.add_paper(
                "Paper", "Author", 2020, project_name="Missing project"
            )


if __name__ == "__main__":
    unittest.main()
