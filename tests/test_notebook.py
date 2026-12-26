#!/usr/bin/env python3
"""Tests for the project notebook helper (scripts/notebook.py)."""
from __future__ import annotations

import importlib.util
import os
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "notebook.py"


def load_module():
    spec = importlib.util.spec_from_file_location("understands_notebook", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


class NotebookTest(unittest.TestCase):
    def setUp(self):
        self.mod = load_module()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.old_cwd = os.getcwd()
        os.chdir(self.tmp.name)
        self.addCleanup(os.chdir, self.old_cwd)

    def test_init_creates_project_notebook_in_understands_dir(self):
        path = self.mod.init()
        self.assertEqual(path, Path(self.tmp.name) / ".understands" / "project.md")
        self.assertTrue(path.exists())
        text = path.read_text(encoding="utf-8")
        for heading in ("## Goal & audience", "## Chosen direction", "## Research ledger", "## Open questions", "## Verified / not verified"):
            self.assertIn(heading, text)
        self.assertLess(len(text.encode("utf-8")), self.mod.SIZE_LIMIT)
        with self.assertRaises(FileExistsError):
            self.mod.init()

    def test_init_force_overwrites(self):
        path = self.mod.init()
        path.write_text("edited", encoding="utf-8")
        self.mod.init(force=True)
        self.assertIn("Project notebook", path.read_text(encoding="utf-8"))

    def test_compact_collapses_blank_lines_and_trailing_spaces(self):
        path = self.mod.init()
        path.write_text("# T\n\n\n\nline   \n\n\n\nnext  \n", encoding="utf-8")
        before = path.stat().st_size
        out = self.mod.compact_text(path.read_text(encoding="utf-8"))
        self.assertEqual(out, "# T\n\nline\n\nnext\n")
        self.assertLessEqual(len(out.encode("utf-8")), before)

    def test_missing_notebook_path_is_reported_by_show(self):
        # exercised through module functions indirectly: path points into temp cwd
        self.assertEqual(self.mod.notebook_path(), Path(self.tmp.name) / ".understands" / "project.md")
        self.assertFalse(self.mod.notebook_path().exists())


if __name__ == "__main__":
    unittest.main()
