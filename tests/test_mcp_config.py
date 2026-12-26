#!/usr/bin/env python3
"""Tests for scripts/mcp_config.py (reversible MCP config helper)."""
from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "mcp_config.py"


def load_module():
    spec = importlib.util.spec_from_file_location("understands_mcp_config", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


class McpConfigTest(unittest.TestCase):
    def setUp(self):
        self.mod = load_module()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.cfg = Path(self.tmp.name) / "opencode.json"

    def test_creates_config_with_backup_on_next_edit(self):
        self.mod.add_local(self.cfg, "everything", "npx -y @modelcontextprotocol/server-everything", [], replace=False)
        data = json.loads(self.cfg.read_text(encoding="utf-8"))
        self.assertEqual(data["$schema"], "https://opencode.ai/config.json")
        self.assertEqual(data["mcp"]["everything"]["type"], "local")
        self.assertEqual(data["mcp"]["everything"]["command"], ["npx", "-y", "@modelcontextprotocol/server-everything"])
        self.assertTrue(data["mcp"]["everything"]["enabled"])
        self.assertEqual(list(Path(self.tmp.name).glob("opencode.json.bak-understands-*")), [])

        self.mod.add_remote(self.cfg, "docs", "https://example.invalid/mcp", [], replace=False)
        backups = list(Path(self.tmp.name).glob("opencode.json.bak-understands-*"))
        self.assertEqual(len(backups), 1)
        first = json.loads(backups[0].read_text(encoding="utf-8"))
        self.assertNotIn("docs", first["mcp"])

    def test_duplicate_requires_replace(self):
        self.mod.add_local(self.cfg, "a", "echo hi", [], replace=False)
        with self.assertRaises(ValueError):
            self.mod.add_local(self.cfg, "a", "echo bye", [], replace=False)
        self.mod.add_local(self.cfg, "a", "echo bye", [], replace=True)
        data = json.loads(self.cfg.read_text(encoding="utf-8"))
        self.assertEqual(data["mcp"]["a"]["command"], ["echo", "bye"])

    def test_env_and_headers_are_not_leaked_in_public_view(self):
        self.mod.add_local(self.cfg, "local1", "npx -y pkg", ["API_KEY=supersecret"], replace=False)
        self.mod.add_remote(self.cfg, "remote1", "https://example.invalid", ["Authorization: Bearer topsecret"], replace=False)
        data = json.loads(self.cfg.read_text(encoding="utf-8"))
        self.assertEqual(data["mcp"]["local1"]["environment"]["API_KEY"], "supersecret")
        self.assertEqual(data["mcp"]["remote1"]["headers"]["Authorization"], "Bearer topsecret")
        public = json.dumps(self.mod.public_view(data))
        self.assertNotIn("supersecret", public)
        self.assertNotIn("topsecret", public)
        self.assertIn("remote1", public)

    def test_remove_and_invalid_json(self):
        self.mod.add_local(self.cfg, "a", "echo hi", [], replace=False)
        self.mod.remove(self.cfg, "a")
        data = json.loads(self.cfg.read_text(encoding="utf-8"))
        self.assertEqual(data["mcp"], {})
        with self.assertRaises(ValueError):
            self.mod.remove(self.cfg, "missing")
        bad = Path(self.tmp.name) / "bad.json"
        bad.write_text("{not json", encoding="utf-8")
        with self.assertRaises(ValueError):
            self.mod.load_config(bad)

    def test_restore_backup_round_trip(self):
        self.mod.add_local(self.cfg, "a", "echo hi", [], replace=False)
        _, backup_path = self.mod.add_remote(self.cfg, "b", "https://example.invalid", [], replace=False)
        self.assertIsNotNone(backup_path)
        self.assertIn("b", json.loads(self.cfg.read_text(encoding="utf-8"))["mcp"])
        current_backup = self.mod.restore_config(self.cfg, backup_path)
        self.assertIsNotNone(current_backup)
        restored = json.loads(self.cfg.read_text(encoding="utf-8"))["mcp"]
        self.assertEqual(list(restored.keys()), ["a"])
        with self.assertRaises(ValueError):
            self.mod.restore_config(self.cfg, Path(self.tmp.name) / "nope.json")


if __name__ == "__main__":
    unittest.main()
