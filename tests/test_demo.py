#!/usr/bin/env python3
"""Tests for the two-demo scaffold (scripts/demo.py + templates/demo.html)."""
from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "demo.py"
TEMPLATE = ROOT / "templates" / "demo.html"


def load_module():
    spec = importlib.util.spec_from_file_location("understands_demo", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


class DemoTest(unittest.TestCase):
    def setUp(self):
        self.mod = load_module()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def test_two_files_same_copy_different_directions(self):
        out = Path(self.tmp.name) / "demos"
        paths = self.mod.build(title="Ship faster", subtitle="Same words, two looks", out_dir=str(out))
        self.assertEqual(len(paths), 2)
        a_text = paths[0].read_text(encoding="utf-8")
        b_text = paths[1].read_text(encoding="utf-8")
        for text in (a_text, b_text):
            self.assertIn("Ship faster", text)
            self.assertIn("Same words, two looks", text)
            self.assertNotIn("{{", text)
            self.assertIn('name="viewport"', text)
            self.assertIn(":focus-visible", text)
            self.assertLess(len(text), 9000)
        self.assertNotEqual(a_text, b_text)
        self.assertIn("--bg: #FAF6EE", a_text)
        self.assertIn("--bg: #FFFDF5", b_text)
        self.assertIn("3px solid #0B0B0B", b_text)

    def test_refuses_overwrite_without_force_then_overwrites(self):
        out = Path(self.tmp.name) / "demos"
        self.mod.build(out_dir=str(out))
        with self.assertRaises(FileExistsError):
            self.mod.build(out_dir=str(out))
        paths = self.mod.build(title="Overwritten", out_dir=str(out), force=True)
        self.assertIn("Overwritten", paths[0].read_text(encoding="utf-8"))

    def test_copy_is_html_escaped(self):
        out = Path(self.tmp.name) / "demos"
        paths = self.mod.build(title="A & B <script>x</script>", out_dir=str(out))
        text = paths[0].read_text(encoding="utf-8")
        self.assertIn("A &amp; B &lt;script&gt;x&lt;/script&gt;", text)
        self.assertNotIn("<script>x</script>", text)

    def test_cli_json_output(self):
        out = Path(self.tmp.name) / "cli"
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), "CLI headline", "--out", str(out), "--json"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual(len(data), 2)
        for key in ("a", "b"):
            path = Path(data[key]["path"])
            self.assertTrue(path.exists())
            self.assertIn("CLI headline", path.read_text(encoding="utf-8"))
            self.assertIn("direction", data[key])


if __name__ == "__main__":
    unittest.main()
