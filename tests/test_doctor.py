#!/usr/bin/env python3
"""Tests for scripts/doctor.py (local capability report, read-only)."""
from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "doctor.py"


def load_module():
    spec = importlib.util.spec_from_file_location("understands_doctor", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


class DoctorTest(unittest.TestCase):
    def setUp(self):
        self.mod = load_module()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.old_cwd = os.getcwd()
        os.chdir(self.tmp.name)
        self.addCleanup(os.chdir, self.old_cwd)

    def test_collect_shape(self):
        data = self.mod.collect()
        self.assertIn("python", data)
        self.assertIsInstance(data["python"], str)
        self.assertIn("git", data["executables"])
        self.assertIn("requests", data["python_modules"])
        self.assertTrue(all(isinstance(v, bool) for v in data["executables"].values()))
        self.assertIsInstance(data["mcp_configs"], list)
        self.assertFalse(data["notebook"]["exists"])

    def test_notebook_detected(self):
        nb = Path(self.tmp.name) / ".understands" / "project.md"
        nb.parent.mkdir(parents=True)
        nb.write_text("hello", encoding="utf-8")
        data = self.mod.collect()
        self.assertTrue(data["notebook"]["exists"])
        self.assertEqual(data["notebook"]["bytes"], 5)

    def test_mcp_config_counts_without_leaking_values(self):
        cfg = Path(self.tmp.name) / "opencode.json"
        cfg.write_text(json.dumps({"mcp": {"a": {"type": "remote", "url": "https://example.invalid", "headers": {"Authorization": "Bearer topsecret"}}}}), encoding="utf-8")
        data = self.mod.collect()
        rendered = json.dumps(data)
        self.assertNotIn("topsecret", rendered)
        self.assertTrue(any(c["servers"] == 1 and c["path"].endswith("opencode.json") for c in data["mcp_configs"]))

    def test_render_text_and_json_cli(self):
        data = self.mod.collect()
        text = self.mod.render_text(data)
        self.assertIn("understands doctor", text)
        self.assertIn("mcp config", text)
        missing = self.mod.render_text(data, missing_only=True)
        self.assertIn("missing executables", missing)
        out = Path(self.tmp.name) / "out.json"
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), "--json"],
            cwd=self.tmp.name, capture_output=True, text=True, check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        parsed = json.loads(proc.stdout)
        self.assertIn("executables", parsed)


if __name__ == "__main__":
    unittest.main()
