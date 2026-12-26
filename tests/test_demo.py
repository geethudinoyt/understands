#!/usr/bin/env python3
"""Tests for the blank-canvas demo scaffold (scripts/demo.py + templates/demo.html)."""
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

    def test_creates_blank_demos_with_same_copy_and_no_baked_theme(self):
        out = Path(self.tmp.name) / "demos"
        paths = self.mod.build(title="Ship faster", subtitle="Same words, design your own look", out_dir=str(out))
        self.assertEqual([p.name for p in paths], ["demo-a.html", "demo-b.html"])
        a_text = paths[0].read_text(encoding="utf-8")
        b_text = paths[1].read_text(encoding="utf-8")
        for text in (a_text, b_text):
            self.assertIn("Ship faster", text)
            self.assertIn("Same words, design your own look", text)
            self.assertNotIn("{{", text)
            self.assertIn('name="viewport"', text)
            self.assertIn(":focus-visible", text)
            self.assertIn("prefers-reduced-motion", text)
            self.assertIn("BLANK CANVAS", text)
            self.assertIn("WIREFRAME ONLY", text)
        # no palette/font/layout presets baked in
        for forbidden in ("#FAF6EE", "#0B0B0B", "#F2E205", "--bg", "font-family: Georgia", "Arial Black"):
            self.assertNotIn(forbidden, a_text)
        self.assertEqual(a_text, b_text)  # same blank canvas + same copy; agent designs each direction

    def test_app_kind_uses_app_shell_markers_without_baked_theme(self):
        out = Path(self.tmp.name) / "app"
        paths = self.mod.build(title="My Editor", out_dir=str(out), kind="app")
        text = paths[0].read_text(encoding="utf-8")
        for marker in ("TOOLBAR", "APP SHELL", "LEFT PANEL", "WORK AREA", "RIGHT PANEL", "BOTTOM PANEL"):
            self.assertIn(marker, text)
        for forbidden in ("#FAF6EE", "#0B0B0B", "--bg", "font-family: Georgia"):
            self.assertNotIn(forbidden, text)
        self.assertIn("My Editor", text)
        with self.assertRaises(ValueError):
            self.mod.build(out_dir=str(out), kind="unknown", force=True)

    def test_count_can_be_more_than_two(self):
        out = Path(self.tmp.name) / "three"
        paths = self.mod.build(out_dir=str(out), count=3)
        self.assertEqual([p.name for p in paths], ["demo-a.html", "demo-b.html", "demo-c.html"])
        with self.assertRaises(ValueError):
            self.mod.build(out_dir=str(out), count=99)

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
            [sys.executable, str(SCRIPT), "CLI headline", "--out", str(out), "--count", "2", "--json"],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual(data["count"], 2)
        self.assertEqual(len(data["files"]), 2)
        for path_str in data["files"]:
            path = Path(path_str)
            self.assertTrue(path.exists())
            self.assertIn("CLI headline", path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
