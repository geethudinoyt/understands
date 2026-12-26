#!/usr/bin/env python3
"""Audit the understands skill: instruction load per profile, reference integrity, command brevity.

Read-only. Useful before every release and after any change to SKILL.md / references.

Usage:
  python scripts/audit.py
  python scripts/audit.py --json
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, List

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))
import triage as triage_mod  # noqa: E402

SKILL_MD = ROOT / "SKILL.md"

PROFILES: Dict[str, str] = {
    "ui_build": "Build an online video editor as a website for creators.",
    "visual": "It's purple everywhere. Don't make it look AI slop, use more colors.",
    "architecture": "Should we use Postgres or SQLite for the backend? What architecture would scale?",
    "research": "Improve SEO for my portfolio, best practice today.",
    "capability": "Look at this reel and make something similar: https://www.instagram.com/reel/abc123/",
    "trivial": "Rename count to total in src/utils.py",
}

# Word budgets (instruction words loaded = SKILL.md + triage-listed refs).
WORD_BUDGETS: Dict[str, int] = {
    "ui_build": 4200,
    "visual": 4600,
    "architecture": 4200,
    "research": 3600,
    "capability": 3800,
    "trivial": 1500,
}

MAX_COMMAND_BODY_LINES = 8
PATH_REF_PATTERN = re.compile(r"(?:reference|scripts|templates|commands)/[A-Za-z0-9_\-/]+\.(?:md|py|html|json|yml)")


def _word_count(text: str) -> int:
    return len([w for w in re.split(r"\s+", text) if w])


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _profile_data(prompt: str) -> Dict[str, Any]:
    old_home = os.environ.get("UNDERSTANDS_HOME")
    with tempfile.TemporaryDirectory(prefix="understands-audit-") as tmp:
        os.environ["UNDERSTANDS_HOME"] = tmp
        try:
            plan = triage_mod.triage(prompt)
        finally:
            if old_home is None:
                os.environ.pop("UNDERSTANDS_HOME", None)
            else:
                os.environ["UNDERSTANDS_HOME"] = old_home

    refs = list(plan.get("refs", []))
    files = ["SKILL.md"] + refs
    words = 0
    lines = 0
    missing: List[str] = []
    for rel in files:
        path = ROOT / rel
        if not path.exists():
            if rel != "SKILL.md":
                missing.append(rel)
            continue
        text = _read(path)
        words += _word_count(text)
        lines += len(text.splitlines())
    return {
        "trivial": bool(plan.get("trivial")),
        "flags": plan.get("flags", {}),
        "refs": refs,
        "files": files,
        "lines": lines,
        "words": words,
        "tokens_est": int(round(words * 1.35)),
        "budget_words": WORD_BUDGETS.get("ui_build", 4200),
        "missing_refs": missing,
    }


def _scan_missing_paths() -> List[str]:
    targets = [SKILL_MD]
    targets += sorted((ROOT / "reference").glob("*.md"))
    targets += sorted((ROOT / "commands").glob("*/*.md"))
    missing: List[str] = []
    for path in targets:
        text = _read(path)
        for match in sorted(set(PATH_REF_PATTERN.findall(text))):
            if not (ROOT / match).exists():
                missing.append(f"{path.relative_to(ROOT)} -> {match}")
    return missing


def _strip_frontmatter(text: str) -> str:
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            return parts[2]
    return text


def _audit_commands() -> Dict[str, Any]:
    issues: List[str] = []
    commands = sorted((ROOT / "commands").glob("*/*.md"))
    max_lines = 0
    for path in commands:
        text = _read(path)
        if not text.startswith("---"):
            issues.append(f"{path.relative_to(ROOT)}: missing frontmatter")
            continue
        head = text.split("---", 2)[1] if text.count("---") >= 2 else ""
        if "description:" not in head:
            issues.append(f"{path.relative_to(ROOT)}: missing description")
        body = _strip_frontmatter(text)
        body_lines = [ln for ln in body.splitlines() if ln.strip()]
        max_lines = max(max_lines, len(body_lines))
        if len(body_lines) > MAX_COMMAND_BODY_LINES:
            issues.append(f"{path.relative_to(ROOT)}: body {len(body_lines)} lines > {MAX_COMMAND_BODY_LINES}")
    return {"count": len(commands), "max_body_lines": max_lines, "issues": issues}


def _audit_skill_frontmatter() -> List[str]:
    issues: List[str] = []
    if not SKILL_MD.exists():
        return ["SKILL.md missing"]
    text = _read(SKILL_MD)
    if not text.startswith("---"):
        issues.append("SKILL.md: missing frontmatter")
        return issues
    head = text.split("---", 2)[1] if text.count("---") >= 2 else ""
    if "name: understands" not in head:
        issues.append("SKILL.md: name should be 'understands'")
    match = re.search(r"description:\s*(.+)", head)
    if not match:
        issues.append("SKILL.md: missing description")
    else:
        description = match.group(1).strip()
        if not (40 <= len(description) <= 1024):
            issues.append(f"SKILL.md: description length {len(description)} outside 40..1024")
    return issues


def audit() -> Dict[str, Any]:
    profiles: Dict[str, Any] = {}
    profile_failures: List[str] = []
    all_missing: List[str] = []
    for name, prompt in PROFILES.items():
        data = _profile_data(prompt)
        budget = WORD_BUDGETS.get(name, 4200)
        data["budget_words"] = budget
        data["over_budget"] = data["words"] > budget
        if data["over_budget"]:
            profile_failures.append(f"{name}: {data['words']} words > budget {budget}")
        for ref in data["missing_refs"]:
            all_missing.append(f"{name}: {ref}")
        profiles[name] = data

    path_missing = _scan_missing_paths()
    commands = _audit_commands()
    fm_issues = _audit_skill_frontmatter()

    version = ""
    version_path = ROOT / "VERSION"
    if version_path.exists():
        version = version_path.read_text(encoding="utf-8").strip()
    else:
        fm_issues.append("VERSION file missing")

    ok = not (profile_failures or path_missing or all_missing or commands["issues"] or fm_issues)
    return {
        "ok": ok,
        "version": version,
        "profiles": profiles,
        "missing_refs": sorted(set(path_missing + all_missing)),
        "commands": commands,
        "frontmatter_issues": fm_issues,
        "profile_failures": profile_failures,
    }


def render_text(data: Dict[str, Any]) -> str:
    lines = [f"understands audit - v{data['version']} - {'OK' if data['ok'] else 'FAIL'}"]
    for name, p in data["profiles"].items():
        mark = "OVER" if p["over_budget"] else "ok"
        lines.append(
            f"  {name:12s} {p['words']:5d}/{p['budget_words']} words ({p['tokens_est']} tok est), {p['lines']} lines, "
            f"{len(p['refs'])} refs [{mark}]"
        )
    if data["missing_refs"]:
        lines.append("missing refs:")
        lines += [f"  - {m}" for m in data["missing_refs"]]
    if data["commands"]["issues"]:
        lines.append("command issues:")
        lines += [f"  - {i}" for i in data["commands"]["issues"]]
    else:
        lines.append(f"commands: {data['commands']['count']} files, max body {data['commands']['max_body_lines']} lines (limit {MAX_COMMAND_BODY_LINES}) - ok")
    if data["frontmatter_issues"]:
        lines.append("frontmatter issues:")
        lines += [f"  - {i}" for i in data["frontmatter_issues"]]
    if data["profile_failures"]:
        lines.append("budget failures:")
        lines += [f"  - {f}" for f in data["profile_failures"]]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit instruction budgets, references and command brevity.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    data = audit()
    if args.json:
        print(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    else:
        print(render_text(data))
    return 0 if data["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
