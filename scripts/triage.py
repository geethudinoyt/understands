#!/usr/bin/env python3
"""Deterministic triage for the understands skill.

Run once per non-trivial user request, cheap and local:

    python scripts/triage.py "<the user's request>"
    python scripts/triage.py "<request>" --json

It prints a tiny plan telling the agent:
  - which flags apply: ask / demo (2 HTML variants) / research / learn
  - which reference file(s) to load (only those — saves tokens)
  - any saved meaning-memory hits for the request
  - budget caps (questions, demos, searches)

It is a router, not a brain: the agent still does the judging.
Trivial requests return `trivial: true` — skip the ceremony and just do them.
Python 3.8+, standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))
import memory as mem  # noqa: E402

# --- signals -----------------------------------------------------------------

# Style/taste words where visual ambiguity is real.
VISUAL = [
    "colorful", "colourful", "colors", "colours", "comic", "style", "redesign",
    "palette", "gradient", "typography", "font", "ai slop", "sloppy", "ugly",
    "modern", "clean", "minimal", "premium", "make it pop", "pop", "boring",
    "pretty", "beautiful", "aesthetic", "look and feel", "looks bad",
    "make it look", "landing page", "theme", "layout", "ui", "ux",
    "web design", "ui design", "brand", "graphic",
]

# Vague quality/fuzzy words (may be low-stakes: default + assumption is enough).
VAGUE = [
    "better", "good", "nice", "improve", "improvement", "optimize", "fix it",
    "make it work", "polished", "smooth", "simple", "unique", "fast", "faster",
    "secure", "scalable", "production ready", "accessible", "accessibility",
    "responsive", "professional",
]

# Architecture / high-stakes choices.
ARCH = [
    "architecture", "stack", "database", "scale", "scaling", "scalable", "deploy",
    "hosting", "framework", "backend", "microservice", "monolith",
    "state management", "auth", "authentication", "security", "encryption",
    "storage", "queue", "cache", "infra", "api design", "schema", "migrate",
    "migration", "payment", "billing", "production", "multi-tenant", "realtime",
    "real-time", "postgres", "postgresql", "sqlite", "mysql", "mongodb", "redis",
]

# Requests where the current world matters (must be looked up, not recalled).
RESEARCH = [
    "seo", "search engine", "discoverable", "discoverability", "llms.txt",
    "ai search", "best practice", "best way", "state of the art", "sota",
    "latest", "current", "trending", "today", "2026", "2027", "compare",
    "versus", " vs ", "which is better", "benchmark", "browser support",
    "device support", "app store", "compliance", "deprecated", "deprecation",
    "cve", "vulnerability", "vulnerabilities", "compatible", "compatibility",
    "alternative to",
]

CORRECTION = [
    "no,", "no i meant", "i meant", "not that", "that's not", "thats not",
    "that is not what", "misunderstood", "wrong", "you got it wrong",
    "i said", "not what i", "actually it's", "actually its",
]

CONFIRM = ["exactly", "yes that's it", "yes thats it", "that's what i meant", "thats what i meant", "perfect,", "correct,", "yes, do that"]


def _norm(text: str) -> str:
    return " ".join(text.lower().split())


def hits(text: str, terms: List[str]) -> List[str]:
    """Word-boundary-ish matches; returns the terms found (in list order)."""
    found: List[str] = []
    for term in terms:
        pattern = r"(?<![a-z0-9])" + re.escape(term.lower()) + r"(?![a-z0-9])"
        if re.search(pattern, text):
            found.append(term.strip())
    return found


def memory_hits(text: str, limit: int = 5) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    for scope, entry in mem.merged_results("all"):
        term = str(entry.get("term", "")).strip()
        if not term:
            continue
        if term.lower() in text:
            out.append({
                "term": term,
                "scope": scope,
                "domain": entry.get("domain", ""),
                "means": entry.get("means", [])[:1],
                "confidence": entry.get("confidence", 0.9),
            })
            if len(out) >= limit:
                break
    return out


def triage(request: str) -> Dict[str, Any]:
    text = _norm(request)

    visual = hits(text, VISUAL)
    vague = hits(text, VAGUE)
    arch = hits(text, ARCH)
    research = hits(text, RESEARCH)
    correction = hits(text, CORRECTION)
    confirm = hits(text, CONFIRM)
    mem_hits = memory_hits(text)

    trivial = not (visual or vague or arch or research or correction or confirm or mem_hits)

    # demo only when visual taste is actually at stake
    demo = bool(visual)
    # ask only when the wrong guess is expensive; vague-only => default + assumption
    ask = bool(arch or visual)
    # learning happens on correction/confirmation only
    learn = bool(correction or confirm)
    # research is selective and timeboxed
    do_research = bool(research) and not trivial

    refs: List[str] = []
    if visual:
        refs += ["reference/design-references.md", "reference/fuzzy-terms.md"]
    elif vague:
        refs += ["reference/fuzzy-terms.md"]
    if arch:
        refs += ["reference/questioning.md"]
    elif visual:
        refs += ["reference/questioning.md"]
    if do_research:
        refs += ["reference/research.md"]
    if learn:
        refs += ["reference/memory.md"]
    # the general how-to-work method accompanies every non-trivial request
    if not trivial:
        refs = ["reference/playbook.md"] + refs
    # stable de-dupe
    refs = list(dict.fromkeys(refs))

    if trivial:
        questions_max = 0
    elif arch and visual:
        questions_max = 4
    elif arch:
        questions_max = 4
    elif visual:
        questions_max = 3
    else:
        questions_max = 0

    next_steps: List[str] = []
    if trivial:
        next_steps.append("Skip the skill ceremony. Do the task directly.")
    else:
        if demo and ask:
            next_steps.append("Show 2 tiny self-contained HTML variants (same copy) - scaffold: `python scripts/demo.py \"<headline>\"` - then ask via the structured question tool.")
        elif ask:
            next_steps.append("Write consequences for each option, then ask via the structured question tool.")
        else:
            next_steps.append("Pick a sensible default, state the assumption in one line, and proceed.")
        if do_research:
            next_steps.append("Research current practice first (timebox <=2 searches, official sources); state the date you checked.")
        if mem_hits:
            next_steps.append("Apply the saved meaning(s) above and say so in a few words.")
        if learn:
            next_steps.append("After the user confirms/corrects, save ONLY the meaning with evidence (never the prompt).")

    search_budget = 2 if do_research else 0
    return {
        "trivial": trivial,
        "flags": {
            "ask": ask,
            "demo": demo,
            "research": do_research,
            "learn": learn,
        },
        "signals": {
            "visual": visual,
            "vague": vague,
            "arch": arch,
            "research": research,
            "correction": correction,
            "confirm": confirm,
        },
        "questions_max": questions_max,
        "search_budget": search_budget,
        "demos_max": 2 if demo else 0,
        "refs": refs,
        "memory": mem_hits,
        "next": next_steps,
    }


def render_text(plan: Dict[str, Any]) -> str:
    if plan["trivial"]:
        return "trivial: yes - skip the skill ceremony; just do the task."
    f = plan["flags"]
    s = plan["signals"]
    lines = [
        "trivial: no",
        "flags: " + " ".join(f"{k}={'yes' if v else 'no'}" for k, v in f.items()),
        "signals: " + ", ".join(f"{k}={v}" for k, v in s.items() if v) if any(s.values()) else "signals: none",
        f"budget: questions<={plan['questions_max']} demos<={plan['demos_max']} searches<={plan['search_budget']}",
        "refs: " + (", ".join(plan["refs"]) if plan["refs"] else "none"),
    ]
    if plan["memory"]:
        lines.append("memory:")
        for h in plan["memory"]:
            domain = f" ({h['domain']})" if h.get("domain") else ""
            means = "; ".join(h.get("means", []))
            lines.append(f"  - {h['term']}{domain} [{h['scope']}]: {means}")
    else:
        lines.append("memory: none")
    lines.append("next:")
    for step in plan["next"]:
        lines.append(f"  - {step}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Cheap deterministic plan for a user request (understands skill).")
    parser.add_argument("request", nargs="?", default="-", help="The user's request text, or '-' to read from stdin.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    request = args.request
    if request == "-":
        request = sys.stdin.read()
    request = (request or "").strip()
    if not request:
        print("No request text provided.", file=sys.stderr)
        return 2

    plan = triage(request)
    if args.json:
        print(json.dumps(plan, ensure_ascii=False, separators=(",", ":")))
    else:
        print(render_text(plan))
    return 0


if __name__ == "__main__":
    sys.exit(main())
