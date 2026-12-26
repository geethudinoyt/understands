#!/usr/bin/env python3
"""Deterministic triage evals for the understands skill.

Runs every case in evals/cases.json through scripts/triage.py and checks the
expected flags, budgets and reference sets. This is the *deterministic* half
of the eval suite (fast, no model). The behavioural half is manual — see
evals/README.md.

Usage:
    python scripts/eval_triage.py
    python scripts/eval_triage.py --json
    python scripts/eval_triage.py --cases path/to/cases.json
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Optional

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))
import triage as triage_mod  # noqa: E402


def compare(expected: Dict[str, Any], actual: Dict[str, Any]) -> List[str]:
    problems: List[str] = []
    if "trivial" in expected and bool(expected["trivial"]) != actual.get("trivial"):
        problems.append(f"trivial: expected {expected['trivial']}, got {actual.get('trivial')}")
    for key, want in expected.get("flags", {}).items():
        got = actual.get("flags", {}).get(key)
        if bool(want) != bool(got):
            problems.append(f"flag {key}: expected {want}, got {got}")
    for key in ("questions_max", "demos_max", "search_budget", "ui_search_budget", "capability_search_budget"):
        if key in expected and expected[key] != actual.get(key):
            problems.append(f"{key}: expected {expected[key]}, got {actual.get(key)}")
    refs = actual.get("refs", [])
    for ref in expected.get("refs_include", []):
        if ref not in refs:
            problems.append(f"missing ref: {ref}")
    for ref in expected.get("refs_exclude", []):
        if ref in refs:
            problems.append(f"unexpected ref: {ref}")
    return problems


def run_cases(cases_path: Optional[Path] = None) -> List[Dict[str, Any]]:
    path = Path(cases_path) if cases_path else ROOT / "evals" / "cases.json"
    data = json.loads(path.read_text(encoding="utf-8"))

    # Isolate from the user's real memory and project files: evals must be deterministic.
    old_cwd = os.getcwd()
    old_home = os.environ.get("UNDERSTANDS_HOME")
    with tempfile.TemporaryDirectory(prefix="understands-eval-") as tmp:
        os.environ["UNDERSTANDS_HOME"] = tmp
        os.chdir(ROOT)
        try:
            results: List[Dict[str, Any]] = []
            for case in data.get("cases", []):
                plan = triage_mod.triage(case["prompt"])
                problems = compare(case.get("expect", {}), plan)
                results.append({
                    "id": case.get("id", "?"),
                    "prompt": case.get("prompt", ""),
                    "pass": not problems,
                    "problems": problems,
                    "flags": plan.get("flags", {}),
                    "trivial": plan.get("trivial"),
                })
            return results
        finally:
            os.chdir(old_cwd)
            if old_home is None:
                os.environ.pop("UNDERSTANDS_HOME", None)
            else:
                os.environ["UNDERSTANDS_HOME"] = old_home


def main() -> int:
    parser = argparse.ArgumentParser(description="Run deterministic triage evals.")
    parser.add_argument("--cases", default=None, help="Path to cases.json (default: evals/cases.json).")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    results = run_cases(Path(args.cases) if args.cases else None)
    passed = sum(1 for r in results if r["pass"])

    if args.json:
        print(json.dumps({"passed": passed, "total": len(results), "results": results}, ensure_ascii=False, separators=(",", ":")))
    else:
        for r in results:
            mark = "PASS" if r["pass"] else "FAIL"
            print(f"[{mark}] {r['id']}")
            for problem in r["problems"]:
                print(f"       - {problem}")
        print(f"\n{passed}/{len(results)} deterministic triage evals passed.")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
