# SPDX-License-Identifier: GPL-3.0-or-later
import importlib.util
from pathlib import Path
import tempfile
import unittest

REPO = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("documentation_check", REPO / "tools/check_documentation.py")
TOOL = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(TOOL)


class DocumentationTests(unittest.TestCase):
    def test_current_canonical_documents_and_citation_are_bundled(self):
        self.assertEqual(TOOL.verify_documentation(REPO), 7)
        self.assertFalse((REPO / "docs/citation/CITATION.cff").exists())

    def test_stale_and_missing_documents_fail_before_release(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            bundled = root / "src/python/brainnet_viewer/resources/documentation"
            bundled.mkdir(parents=True)
            for name in TOOL.DOCUMENTS:
                (root / name).write_bytes(b"canonical")
                (bundled / name).write_bytes(b"canonical")
            self.assertEqual(TOOL.verify_documentation(root), 7)
            (bundled / "CHANGELOG.md").write_bytes(b"older")
            (root / "CITATION.cff").unlink()
            with self.assertRaises(ValueError) as caught:
                TOOL.verify_documentation(root)
            self.assertIn("CHANGELOG.md", str(caught.exception))
            self.assertIn("CITATION.cff", str(caught.exception))
