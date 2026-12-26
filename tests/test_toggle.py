#!/usr/bin/env python3
"""Tests for the on/off toggle and its effect on triage."""
from __future__ import annotations

import importlib.util
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))


def load_module(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / filename)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


class ToggleTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.home = Path(self.temp.name) / "home"
        self.old_cwd = os.getcwd()
        os.chdir(ROOT)
        self.env = mock.patch.dict(os.environ, {"UNDERSTANDS_HOME": str(self.home)}, clear=False)
        self.env.start()
        self.toggle = load_module("understands_toggle_test", "toggle.py")
        self.triage = load_module("understands_triage_toggle_test", "triage.py")

    def tearDown(self):
        self.env.stop()
        os.chdir(self.old_cwd)
        self.temp.cleanup()

    def test_default_on_and_state_file_is_compact(self):
        self.assertTrue(self.toggle.is_enabled())
        self.assertEqual(self.toggle.label(True), "understands: on")
        self.toggle.set_enabled(False)
        raw = (self.home / "state.json").read_text(encoding="utf-8")
        self.assertEqual(raw, '{"enabled":false}\n')
        self.assertFalse(self.toggle.is_enabled())
        self.toggle.set_enabled(not self.toggle.is_enabled())
        self.assertTrue(self.toggle.is_enabled())

    def test_triage_disabled_plan_when_off(self):
        self.toggle.set_enabled(False)
        plan = self.triage.triage("It's purple everywhere. Don't make it look AI slop, use more colors.")
        self.assertTrue(plan["disabled"])
        self.assertTrue(plan["trivial"])
        self.assertEqual(plan["refs"], [])
        self.assertFalse(plan["flags"]["ask"])
        self.assertIn("understands: off", self.triage.render_text(plan))

        self.toggle.set_enabled(True)
        plan2 = self.triage.triage("It's purple everywhere. Don't make it look AI slop, use more colors.")
        self.assertFalse(plan2["trivial"])
        self.assertTrue(plan2["flags"]["ask"])

    def test_install_policy_and_budget_mode(self):
        self.assertEqual(self.toggle.get_install_policy(), "ask")
        self.assertEqual(self.toggle.get_mode(), "standard")
        self.toggle.set_install_policy("auto-low-risk")
        self.toggle.set_mode("quick")
        state = json.loads((self.home / "state.json").read_text(encoding="utf-8"))
        self.assertEqual(state["install_policy"], "auto-low-risk")
        self.assertEqual(state["mode"], "quick")
        self.assertEqual(self.toggle.get_install_policy(), "auto-low-risk")
        self.assertEqual(self.toggle.get_mode(), "quick")
        with self.assertRaises(ValueError):
            self.toggle.set_install_policy("yolo")
        with self.assertRaises(ValueError):
            self.toggle.set_mode("turbo")

        # quick mode tightens triage budgets and exposes policy
        ui = self.triage.triage("Build an online video editor as a website for creators.")
        self.assertEqual(ui["ui_search_budget"], 2)
        self.assertEqual(ui["mode"], "quick")
        self.assertEqual(ui["install_policy"], "auto-low-risk")
        cap = self.triage.triage("Look at this reel and make something similar: https://instagram.com/reel/x")
        self.assertEqual(cap["capability_search_budget"], 1)
        research = self.triage.triage("Improve SEO, best practice today")
        self.assertEqual(research["search_budget"], 1)

        # back to standard restores budgets
        self.toggle.set_mode("standard")
        ui2 = self.triage.triage("Build an online video editor as a website for creators.")
        self.assertEqual(ui2["ui_search_budget"], 4)
        cap2 = self.triage.triage("Look at this reel and make something similar: https://instagram.com/reel/x")
        self.assertEqual(cap2["capability_search_budget"], 3)

    def test_env_override_disables(self):
        self.toggle.set_enabled(True)
        with mock.patch.dict(os.environ, {"UNDERSTANDS_ENABLED": "off"}):
            self.assertFalse(self.toggle.is_enabled())
            plan = self.triage.triage("make it look modern and clean")
            self.assertTrue(plan.get("disabled"))


if __name__ == "__main__":
    unittest.main()
