#!/usr/bin/env python3
"""Runs the deterministic triage eval cases as part of the unit test suite."""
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
    spec = importlib.util.spec_from_file_location("understands_eval_triage", SCRIPTS / "eval_triage.py")
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


class EvalCasesTest(unittest.TestCase):
    def test_all_eval_cases_pass(self):
        mod = load_module()
        results = mod.run_cases()
        self.assertGreaterEqual(len(results), 10)
        failures = [r for r in results if not r["pass"]]
        message = "\n".join(f"{r['id']}: {r['problems']}" for r in failures)
        self.assertEqual(failures, [], f"eval failures:\n{message}")


if __name__ == "__main__":
    unittest.main()
