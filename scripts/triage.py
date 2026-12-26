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
import toggle as toggle_mod  # noqa: E402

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

# Building something user-facing (UI pass even if the user never said "design").
BUILD_VERBS = [
    "build", "create", "make", "design", "redesign", "clone", "develop",
    "scaffold", "launch", "code", "need", "want", "i'd like", "i would like",
]
UI_TARGETS = [
    "website", "web page", "webpage", "landing page", "web app", "webapp",
    "dashboard", "saas", "portfolio", "editor", "storefront", "checkout",
    "admin panel", "frontend", "homepage", "single page", "ui", "interface",
    "site", "mobile app", "app store", "game", "store",
]

# References the agent cannot open directly (media / files / design sources).
CAPABILITY = [
    "reel", "tiktok", "instagram", "youtube", "video link", "watch this",
    "look at this", "screenshot", "figma", "pdf", "docx", "xlsx", "spreadsheet",
    "audio file", "voice note", "motion graphics", "animation", "mp4", "mov",
    "webm", "png file", "jpg", "jpeg", "design file", "sketch file", "use a tool",
    "mcp", "plugin", "scrape", "scraping", "crawler", "crawl", "browser automation",
    "playwright", "puppeteer", "transcribe", "transcription", "ocr", "screen record",
    "screen recording", "generate images", "image generation", "text to speech", "tts",
    "video editing", "crop video", "compress video", "convert video", "extract audio",
    "excel file", "csv", "send email", "calendar", "telegram", "whatsapp",
]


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


def notebook_info() -> Optional[Dict[str, Any]]:
    path = Path.cwd() / ".understands" / "project.md"
    if path.exists():
        try:
            return {"path": ".understands/project.md", "bytes": path.stat().st_size}
        except OSError:
            return {"path": ".understands/project.md", "bytes": 0}
    return None


def disabled_plan() -> Dict[str, Any]:
    flags = {"ask": False, "demo": False, "research": False, "learn": False, "ui_plan": False, "capability": False}
    return {
        "disabled": True,
        "trivial": True,
        "flags": flags,
        "signals": {},
        "questions_max": 0,
        "search_budget": 0,
        "ui_search_budget": 0,
        "capability_search_budget": 0,
        "mode": "standard",
        "install_policy": "ask",
        "demos_max": 0,
        "refs": [],
        "memory": [],
        "notebook": None,
        "next": ["Skill disabled by the user; skip the skill and do the task normally."],
    }


def triage(request: str) -> Dict[str, Any]:
    if not toggle_mod.is_enabled():
        return disabled_plan()

    text = _norm(request)

    visual = hits(text, VISUAL)
    vague = hits(text, VAGUE)
    arch = hits(text, ARCH)
    research = hits(text, RESEARCH)
    correction = hits(text, CORRECTION)
    confirm = hits(text, CONFIRM)
    mem_hits = memory_hits(text)

    build_verbs = hits(text, BUILD_VERBS)
    ui_targets = hits(text, UI_TARGETS)
    ui_plan = bool(build_verbs and ui_targets)
    capability = hits(text, CAPABILITY)

    trivial = not (visual or vague or arch or research or correction or confirm or mem_hits or ui_plan or capability)

    # show direction options for taste requests AND for any UI build (so the user picks, not the agent)
    demo = bool(visual or ui_plan)
    # ask only when the wrong guess is expensive; vague-only => default + assumption
    ask = bool(arch or visual or ui_plan)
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
    elif visual or ui_plan:
        refs += ["reference/questioning.md"]
    if ui_plan:
        refs += ["reference/ui-craft.md", "reference/visual-craft.md", "reference/orchestration.md", "reference/design-references.md"]
    if capability:
        refs += ["reference/capability-research.md"]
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
    elif ui_plan:
        questions_max = 3
    elif capability:
        questions_max = 1
    else:
        questions_max = 0

    next_steps: List[str] = []
    if trivial:
        next_steps.append("Skip the skill ceremony. Do the task directly.")
    else:
        if demo and ask:
            kind_hint = "--kind app" if ui_plan else "--kind page"
            next_steps.append(f"Research 5-7 references for this brief -> invent 2-3 genuinely different directions -> pick the 2 best -> blank scaffold `python scripts/demo.py \"<headline>\" {kind_hint} --count 2` (no theme baked; app=app-shell for tools, page=content sites) -> design each yourself (not colour swaps) -> ask via the structured question tool: this / that / try again / something else. Do not build the site before the user picks a direction.")
        elif ask:
            next_steps.append("Write consequences for each option (questioning.md); explain why each question matters; then ask via the structured question tool.")
        elif not capability:
            next_steps.append("Pick a sensible default, state the assumption in one line, and proceed.")
        if ui_plan:
            next_steps.append("UI pass before coding: classify product form (marketing page vs app/tool screen) -> research product & feature landscape -> build an interaction map (must-have controls/flows; every control must actually work) -> learn relevant design principles -> 5-7 references across category/adjacent/wildcard (<= ui_search_budget, open them) -> invent 2-3 direction cards, pick best 2 -> AI-slop + logo-swap + surface-rule audits -> parallel roles via orchestration.md if host supports subagents (research -> build -> review/QA) -> app-shell demos -> craft via visual-craft.md; use vision/screenshots if available.")
        if capability:
            next_steps.append("Check existing tools first (scripts/doctor.py); if still missing, research ONE free/trusted tool/skill/MCP, explain what changes for the output, and install only under the install_policy (default: ask; auto-low-risk only for free+open-source+local+no-key+reversible) - see reference/capability-research.md.")
        if do_research:
            next_steps.append("Research current practice first (timebox <= search_budget, official sources, triangulate); state the date you checked.")
        if mem_hits:
            next_steps.append("Apply the saved meaning(s) above and say so in a few words.")
        if learn:
            next_steps.append("After the user confirms/corrects, save ONLY the meaning/preference with evidence (never the prompt).")

    mode = toggle_mod.get_mode()
    install_policy = toggle_mod.get_install_policy()

    search_budget = 2 if do_research else 0
    ui_search_budget = 4 if ui_plan else 0
    capability_search_budget = 3 if capability else 0
    if mode == "quick":
        search_budget = min(search_budget, 1) if do_research else 0
        ui_search_budget = min(ui_search_budget, 2) if ui_plan else 0
        capability_search_budget = min(capability_search_budget, 1) if capability else 0

    return {
        "trivial": trivial,
        "flags": {
            "ask": ask,
            "demo": demo,
            "research": do_research,
            "learn": learn,
            "ui_plan": ui_plan,
            "capability": bool(capability),
        },
        "signals": {
            "visual": visual,
            "vague": vague,
            "arch": arch,
            "research": research,
            "correction": correction,
            "confirm": confirm,
            "build": build_verbs,
            "ui_targets": ui_targets,
            "capability": capability,
        },
        "questions_max": questions_max,
        "search_budget": search_budget,
        "ui_search_budget": ui_search_budget,
        "capability_search_budget": capability_search_budget,
        "mode": mode,
        "install_policy": install_policy,
        "demos_max": 2 if demo else 0,
        "refs": refs,
        "memory": mem_hits,
        "notebook": notebook_info(),
        "next": next_steps,
    }


def render_text(plan: Dict[str, Any]) -> str:
    if plan.get("disabled"):
        return "understands: off - skill disabled by user (run /understands or toggle.py on to enable)."
    if plan["trivial"]:
        return "trivial: yes - skip the skill ceremony; just do the task."
    f = plan["flags"]
    s = plan["signals"]
    lines = [
        "trivial: no",
        "flags: " + " ".join(f"{k}={'yes' if v else 'no'}" for k, v in f.items()),
        "signals: " + ", ".join(f"{k}={v}" for k, v in s.items() if v) if any(s.values()) else "signals: none",
        f"budget: questions<={plan['questions_max']} demos<={plan['demos_max']} searches<={plan['search_budget']} ui_searches<={plan.get('ui_search_budget', 0)} cap_searches<={plan.get('capability_search_budget', 0)}",
        f"policy: mode={plan.get('mode', 'standard')} install_policy={plan.get('install_policy', 'ask')}",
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
    nb = plan.get("notebook")
    lines.append(f"notebook: {nb['path']} ({nb['bytes']} bytes) - read it first, update it after confirmed decisions" if nb else "notebook: none")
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
