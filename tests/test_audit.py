#!/usr/bin/env python3
"""Tests for the skill audit: budgets, reference integrity, command brevity."""
from __future__ import annotations

import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))


def load_module():
    spec = importlib.util.spec_from_file_location("understands_audit", SCRIPTS / "audit.py")
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


class AuditTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.mod = load_module()
        cls.data = cls.mod.audit()

    def test_audit_passes(self):
        self.assertTrue(self.data["ok"], self.mod.render_text(self.data))

    def test_ui_instruction_load_is_slim(self):
        ui = self.data["profiles"]["ui_build"]
        self.assertEqual(ui["refs"], ["reference/playbook.md", "reference/ui-craft.md"])
        self.assertLessEqual(ui["words"], 4200)
        self.assertLessEqual(ui["tokens_est"], 5700)

    def test_trivial_loads_no_refs(self):
        triv = self.data["profiles"]["trivial"]
        self.assertTrue(triv["trivial"])
        self.assertEqual(triv["refs"], [])

    def test_all_profiles_within_budget_and_refs_exist(self):
        for name, p in self.data["profiles"].items():
            self.assertFalse(p["over_budget"], f"{name} over budget: {p['words']} > {p['budget_words']}")
            self.assertTrue((ROOT / "SKILL.md").exists())
            for ref in p["refs"]:
                self.assertTrue((ROOT / ref).exists(), f"missing ref {ref} in profile {name}")
        self.assertEqual(self.data["missing_refs"], [])

    def test_commands_are_short(self):
        cmds = self.data["commands"]
        self.assertGreaterEqual(cmds["count"], 6)
        self.assertEqual(cmds["issues"], [])
        self.assertLessEqual(cmds["max_body_lines"], self.mod.MAX_COMMAND_BODY_LINES)

    def test_version_file_matches_semver(self):
        self.assertRegex(self.data["version"], r"^\d+\.\d+\.\d+$")


if __name__ == "__main__":
    unittest.main()
