#!/usr/bin/env python3
"""Tests for understands' deterministic triage router.

Run:  python -m unittest discover -s tests -v
"""
from __future__ import annotations

import importlib.util
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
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


class TriageTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.home = Path(self.temp.name) / "home"
        self.project = Path(self.temp.name) / "project"
        self.project.mkdir(parents=True, exist_ok=True)
        self.old_cwd = os.getcwd()
        os.chdir(self.project)
        self.env = mock.patch.dict(
            os.environ,
            {"UNDERSTANDS_HOME": str(self.home), "UNDERSTANDS_MEMORY": "on"},
            clear=False,
        )
        self.env.start()
        # memory/triage resolve paths at call time, so importing here is fine
        self.mem = load_module("understands_memory_triage_test", "memory.py")
        self.triage = load_module("understands_triage_test", "triage.py")
        # make sure triage's imported memory module uses our patched env too
        self.triage.mem = self.mem

    def tearDown(self):
        self.env.stop()
        os.chdir(self.old_cwd)
        self.temp.cleanup()

    def _save(self, term, means, domain=""):
        self.mem.cmd_set(
            argparse_ns(term=term, means=means, avoid=[], domain=domain, evidence="", confidence=0.9, scope="global")
        )

    def test_visual_prompt_gets_two_demos_and_question_budget(self):
        p = self.triage.triage("It's purple everywhere. Don't make it look like AI slop, use more colors.")
        self.assertFalse(p["trivial"])
        self.assertTrue(p["flags"]["demo"])
        self.assertTrue(p["flags"]["ask"])
        self.assertFalse(p["flags"]["research"])
        self.assertEqual(p["demos_max"], 2)
        self.assertEqual(p["questions_max"], 3)
        self.assertIn("reference/ui-craft.md", p["refs"])
        self.assertIn("reference/fuzzy-terms.md", p["refs"])
        self.assertIn("reference/playbook.md", p["refs"])
        self.assertNotIn("reference/questioning.md", p["refs"])
        self.assertEqual(p["search_budget"], 0)

    def test_architecture_prompt_asks_without_demos_or_research(self):
        p = self.triage.triage("Should we use Postgres or SQLite for the backend? What architecture would scale?")
        self.assertTrue(p["flags"]["ask"])
        self.assertFalse(p["flags"]["demo"])
        self.assertFalse(p["flags"]["research"])
        self.assertIn("reference/questioning.md", p["refs"])
        self.assertEqual(p["demos_max"], 0)
        self.assertEqual(p["questions_max"], 4)

    def test_research_only_when_asked_for_current_practice(self):
        p = self.triage.triage("Improve SEO for my portfolio site with best practice today")
        self.assertTrue(p["flags"]["research"])
        self.assertEqual(p["search_budget"], 2)
        self.assertIn("reference/research.md", p["refs"])
        self.assertFalse(p["flags"]["demo"])

    def test_trivial_change_skips_ceremony(self):
        p = self.triage.triage("Rename the variable count to total in src/utils.py")
        self.assertTrue(p["trivial"])
        self.assertEqual(p["questions_max"], 0)
        self.assertEqual(p["refs"], [])
        self.assertEqual(p["search_budget"], 0)
        self.assertFalse(p["flags"]["research"])

    def test_correction_triggers_learning_and_memory_ref(self):
        p = self.triage.triage("No, I meant multiple colors, not rainbow flashing.")
        self.assertFalse(p["trivial"])
        self.assertTrue(p["flags"]["learn"])
        self.assertIn("reference/memory.md", p["refs"])
        self.assertFalse(p["flags"]["research"])

    def test_memory_hits_are_included_in_plan(self):
        self._save("colorful", ["multi-accent palette: primary + secondary + 1-2 accents"], domain="web")
        p = self.triage.triage("Make this page more colorful please")
        self.assertEqual(len(p["memory"]), 1)
        self.assertEqual(p["memory"][0]["term"], "colorful")
        self.assertIn("multi-accent palette", p["memory"][0]["means"][0])
        self.assertFalse(p["trivial"])

    def test_json_output_is_compact_and_valid(self):
        plan = self.triage.triage("make it look modern and clean")
        raw = json.dumps(plan, ensure_ascii=False, separators=(",", ":"))
        parsed = json.loads(raw)
        self.assertEqual(parsed["flags"]["demo"], True)
        self.assertNotIn("\n", raw)
        self.assertIn('"flags":{', raw)
        self.assertLess(len(raw), 1500)
        self.assertIn("trivial: no", self.triage.render_text(plan))


class argparse_ns:
    def __init__(self, **kw):
        self.__dict__.update(kw)


if __name__ == "__main__":
    unittest.main()
