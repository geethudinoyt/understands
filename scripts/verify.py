#!/usr/bin/env python3
"""Release verification for the understands skill.

Runs every automated check in sequence and prints a compact summary:
  1. unit tests            (python -m unittest discover -s tests)
  2. deterministic evals   (python scripts/eval_triage.py)
  3. skill audit           (python scripts/audit.py)

Exit code 0 only if all pass. Behavioural checks (does a model actually follow
the skill?) are manual — see evals/smoke.md.

Usage:
  python scripts/verify.py
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path
from typing import List, Tuple

ROOT = Path(__file__).resolve().parent.parent

STEPS: List[Tuple[str, List[str]]] = [
    ("unit tests", [sys.executable, "-m", "unittest", "discover", "-s", "tests"]),
    ("triage evals", [sys.executable, "scripts/eval_triage.py"]),
    ("skill audit", [sys.executable, "scripts/audit.py"]),
]


def _safe(text: str) -> str:
    """ASCII-safe so the summary never crashes on any terminal encoding."""
    return text.encode("ascii", "replace").decode("ascii")


def run_step(name: str, cmd: List[str]) -> bool:
    proc = subprocess.run(
        cmd, cwd=str(ROOT), capture_output=True, text=True,
        encoding="utf-8", errors="replace", check=False,
    )
    passed = proc.returncode == 0
    print(f"[{'PASS' if passed else 'FAIL'}] {name}")
    combined = (proc.stdout or "") + "\n" + (proc.stderr or "")
    tail = [line for line in combined.splitlines() if line.strip()][-3:]
    for line in tail:
        print("       " + _safe(line.strip()))
    return passed


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # type: ignore[attr-defined]
    except Exception:
        pass
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip() if (ROOT / "VERSION").exists() else "?"
    print(f"understands verify — v{version}")
    ok = True
    for name, cmd in STEPS:
        ok = run_step(name, cmd) and ok
    print("manual smoke tests (fresh session, skill ON): see evals/smoke.md — model obedience is not verifiable by code.")
    print("RESULT: " + ("ALL AUTOMATED CHECKS PASSED" if ok else "FAILED"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
