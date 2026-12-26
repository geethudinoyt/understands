#!/usr/bin/env python3
"""Tests for understands's tiny meaning-memory (stdlib unittest only).

Run:  python -m unittest discover -s tests -v
"""
from __future__ import annotations

import argparse
import importlib.util
import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "memory.py"


def load_module():
    spec = importlib.util.spec_from_file_location("understands_memory", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


class MemoryTest(unittest.TestCase):
    def setUp(self):
        self.mod = load_module()
        self.tmp = tempfile.TemporaryDirectory()
        self.home = Path(self.tmp.name) / "home"
        self.project = Path(self.tmp.name) / "project"
        self.project.mkdir(parents=True, exist_ok=True)
        self.old_cwd = os.getcwd()
        os.chdir(self.project)
        self.env = mock.patch.dict(
            os.environ,
            {"UNDERSTANDS_HOME": str(self.home), "UNDERSTANDS_MEMORY": "on"},
            clear=False,
        )
        self.env.start()

    def tearDown(self):
        self.env.stop()
        os.chdir(self.old_cwd)
        self.tmp.cleanup()

    def call(self, func, **kwargs):
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = func(argparse.Namespace(**kwargs))
        return code, buf.getvalue()

    def test_set_resolve_roundtrip_and_tiny_file(self):
        code, _ = self.call(
            self.mod.cmd_set,
            term="colorful",
            means=["multi-accent palette", "1 primary + 1 secondary + accents"],
            avoid=["rainbow flashing"],
            domain="web",
            evidence="user: not purple slop, use more colors",
            confidence=0.9,
            scope="global",
        )
        self.assertEqual(code, 0)

        path = self.home / "preferences.json"
        raw = path.read_bytes()
        self.assertLess(len(raw), 400, "entry should be compact and small")
        self.assertNotIn(b"\n", raw.rstrip(b"\n"))
        entry = json.loads(raw.decode("utf-8"))["entries"][0]
        self.assertNotIn("scope", entry)
        self.assertEqual(entry["term"], "colorful")

        buf = io.StringIO()
        with redirect_stdout(buf):
            code = self.mod.cmd_resolve(
                argparse.Namespace(term="colorful", domain="web", scope="all", json=True)
            )
        self.assertEqual(code, 0)
        found = json.loads(buf.getvalue())
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0]["scope"], "global")
        self.assertIn("multi-accent palette", found[0]["means"])

    def test_project_overrides_global(self):
        self.call(
            self.mod.cmd_set,
            term="colorful", means=["global meaning"], avoid=[], domain="web",
            evidence="", confidence=0.9, scope="global",
        )
        self.call(
            self.mod.cmd_set,
            term="colorful", means=["project meaning"], avoid=[], domain="web",
            evidence="", confidence=0.9, scope="project",
        )
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.mod.cmd_resolve(argparse.Namespace(term="colorful", domain="web", scope="all", json=True))
        found = json.loads(buf.getvalue())
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0]["scope"], "project")
        self.assertEqual(found[0]["means"], ["project meaning"])

    def test_domainless_matches_any_domain(self):
        self.call(
            self.mod.cmd_set,
            term="clean", means=["minimal, not empty"], avoid=[], domain="",
            evidence="", confidence=0.9, scope="global",
        )
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.mod.cmd_resolve(argparse.Namespace(term="clean", domain="web", scope="all", json=True))
        found = json.loads(buf.getvalue())
        self.assertEqual(len(found), 1)

    def test_caps_and_truncation(self):
        self.call(
            self.mod.cmd_set,
            term="x" * 100,
            means=["A" * 400, "B", "C", "D", "E"],
            avoid=["1" * 300, "2", "3", "4"],
            domain="web",
            evidence="E" * 300,
            confidence=0.9,
            scope="global",
        )
        data = json.loads((self.home / "preferences.json").read_text(encoding="utf-8"))
        entry = data["entries"][0]
        self.assertLessEqual(len(entry["term"]), 60)
        self.assertLessEqual(len(entry["means"]), self.mod.MAX_MEANS)
        self.assertLessEqual(len(entry["avoid"]), self.mod.MAX_AVOID)
        for item in entry["means"] + entry["avoid"]:
            self.assertLessEqual(len(item), self.mod.MAX_TEXT)
        self.assertLessEqual(len(entry["evidence"]), self.mod.MAX_EVIDENCE)

    def test_prune_keeps_highest_confidence(self):
        original = self.mod.MAX_ENTRIES
        try:
            self.mod.MAX_ENTRIES = 3
            for i in range(5):
                self.call(
                    self.mod.cmd_set,
                    term=f"term{i}", means=[f"meaning {i}"], avoid=[], domain="",
                    evidence="", confidence=0.5 + i * 0.1, scope="global",
                )
            data = json.loads((self.home / "preferences.json").read_text(encoding="utf-8"))
            self.assertEqual(len(data["entries"]), 3)
            kept = sorted(e["term"] for e in data["entries"])
            self.assertEqual(kept, ["term2", "term3", "term4"])
        finally:
            self.mod.MAX_ENTRIES = original

    def test_forget_and_disabled(self):
        self.call(
            self.mod.cmd_set,
            term="pop", means=["strong contrast, one focal point"], avoid=[], domain="",
            evidence="", confidence=0.9, scope="global",
        )
        code, _ = self.call(
            self.mod.cmd_forget, term="pop", domain="", scope="all"
        )
        self.assertEqual(code, 0)
        data = json.loads((self.home / "preferences.json").read_text(encoding="utf-8"))
        self.assertEqual(data["entries"], [])

        with mock.patch.dict(os.environ, {"UNDERSTANDS_MEMORY": "off"}):
            code, _ = self.call(
                self.mod.cmd_set,
                term="pop", means=["x"], avoid=[], domain="",
                evidence="", confidence=0.9, scope="global",
            )
        self.assertEqual(code, 2)

    def test_preference_kind_profile_and_compact(self):
        self.call(
            self.mod.cmd_set,
            term="two-demos-first", means=["show two demo variants before building"],
            avoid=["single take with no options"], domain="", evidence="user: show me two options first",
            confidence=0.9, kind="preference", scope="global",
        )
        self.call(
            self.mod.cmd_set,
            term="colorful", means=["multi-accent palette"], avoid=[], domain="",
            evidence="", confidence=0.9, kind="meaning", scope="global",
        )
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = self.mod.cmd_profile(argparse.Namespace(scope="all", json=True))
        self.assertEqual(code, 0)
        data = json.loads(buf.getvalue())
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["term"], "two-demos-first")
        self.assertEqual(data[0]["kind"], "preference")

        buf = io.StringIO()
        with redirect_stdout(buf):
            self.mod.cmd_resolve(argparse.Namespace(term="two-demos-first", domain="", scope="all", json=True, kind="preference"))
        self.assertEqual(len(json.loads(buf.getvalue())), 1)

        code, out = self.call(self.mod.cmd_compact)
        self.assertEqual(code, 0)
        self.assertIn("saved", out)
        self.assertIn("compact", out)

    def test_stats_reports_size(self):
        self.call(
            self.mod.cmd_set,
            term="sneha", means=["friendship"], avoid=[], domain="",
            evidence="", confidence=0.9, scope="global",
        )
        code, out = self.call(self.mod.cmd_stats)
        self.assertEqual(code, 0)
        self.assertIn("1 entries", out)
        self.assertIn("bytes", out)


if __name__ == "__main__":
    unittest.main()
