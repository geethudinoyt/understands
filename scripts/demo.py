#!/usr/bin/env python3
"""Two-demo scaffold for the understands skill.

Creates TWO small self-contained HTML files with the SAME copy and two clearly
different visual directions, so the agent only has to edit the direction and
the user can compare side by side.

    python scripts/demo.py "A headline that says the thing"
    python scripts/demo.py "Title" --subtitle "Copy" --out ./demos --force

Outputs (default ./demos/):
    demo-a.html   editorial warm: cream paper, serif display, soft shadow, rounded
    demo-b.html   neo-brutalist: thick ink borders, hard offset shadow, yellow/blue, mono body

Direction lives in the CSS custom properties at the top of each file
(--bg, --ink, --primary, --accent, --border, --shadow, --font-*). Keep the
copy identical between A and B; change only the direction.

Python 3.8+, standard library only.
"""
from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

TEMPLATE = Path(__file__).resolve().parent.parent / "templates" / "demo.html"

DEFAULT_COPY: Dict[str, str] = {
    "brand": "Demo Brand",
    "eyebrow": "One clear idea",
    "title": "A headline that says the thing",
    "subtitle": "Same copy in both files. Change the direction, not the words.",
    "cta_primary": "Get started",
    "cta_secondary": "See how it works",
    "feature1": "Fast",
    "feature1_text": "Opens in a blink. No weight to carry around.",
    "feature2": "Simple",
    "feature2_text": "One obvious next step on every screen.",
    "feature3": "Yours",
    "feature3_text": "Your palette, your type, your voice.",
    "footer": "A tiny demo built to compare two directions side by side.",
}

PRESETS: Dict[str, Dict[str, str]] = {
    "a": {
        "label": "editorial warm - cream paper, serif display, red + teal, soft shadow, rounded",
        "bg": "#FAF6EE",
        "surface": "#FFFFFF",
        "ink": "#14110F",
        "muted": "#6B625A",
        "primary": "#D7263D",
        "btn_ink": "#FFFFFF",
        "accent": "#1B9AAA",
        "radius": "12px",
        "border": "1px solid #E6DED2",
        "shadow": "0 12px 32px rgba(20,17,15,0.08)",
        "font_display": "Georgia, 'Times New Roman', serif",
        "font_body": "system-ui, -apple-system, 'Segoe UI', sans-serif",
    },
    "b": {
        "label": "neo-brutalist - thick ink borders, hard offset shadow, yellow + blue, mono body",
        "bg": "#FFFDF5",
        "surface": "#FFFFFF",
        "ink": "#0B0B0B",
        "muted": "#3A3A3A",
        "primary": "#F2E205",
        "btn_ink": "#0B0B0B",
        "accent": "#2F6BFF",
        "radius": "0px",
        "border": "3px solid #0B0B0B",
        "shadow": "6px 6px 0 #0B0B0B",
        "font_display": "'Arial Black', 'Segoe UI Black', system-ui, sans-serif",
        "font_body": "'Courier New', ui-monospace, monospace",
    },
}


def render(preset: Dict[str, str], copy: Dict[str, str]) -> str:
    template = TEMPLATE.read_text(encoding="utf-8")
    values: Dict[str, str] = {}
    for key in ("bg", "surface", "ink", "muted", "primary", "btn_ink", "accent", "radius", "border", "shadow", "font_display", "font_body"):
        values[key] = preset[key]
    for key, value in copy.items():
        values[key] = html.escape(str(value), quote=True)
    out = template
    for key, value in values.items():
        out = out.replace("{{" + key + "}}", value)
    return out


def build(title: str = "", subtitle: str = "", out_dir: str = "demos", force: bool = False) -> List[Path]:
    copy = dict(DEFAULT_COPY)
    if title.strip():
        copy["title"] = title.strip()
    if subtitle.strip():
        copy["subtitle"] = subtitle.strip()

    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    written: List[Path] = []
    for key in ("a", "b"):
        path = out / f"demo-{key}.html"
        if path.exists() and not force:
            raise FileExistsError(f"{path} exists (use --force to overwrite)")
        path.write_text(render(PRESETS[key], copy), encoding="utf-8")
        written.append(path)
    return written


def main() -> int:
    parser = argparse.ArgumentParser(description="Create demo-a.html and demo-b.html with the same copy, two directions.")
    parser.add_argument("title", nargs="?", default="", help="Headline copy used in both demos (default if omitted).")
    parser.add_argument("--subtitle", default="", help="Subtitle copy used in both demos.")
    parser.add_argument("--out", default="demos", help="Output directory (default: ./demos).")
    parser.add_argument("--force", action="store_true", help="Overwrite existing demo files.")
    parser.add_argument("--json", action="store_true", help="Print a compact JSON result.")
    args = parser.parse_args()

    try:
        paths = build(title=args.title, subtitle=args.subtitle, out_dir=args.out, force=args.force)
    except FileExistsError as exc:
        print(f"{exc}. Use --force to overwrite.", file=sys.stderr)
        return 2

    result = {"a": {"path": str(paths[0]), "direction": PRESETS["a"]["label"]}, "b": {"path": str(paths[1]), "direction": PRESETS["b"]["label"]}}
    if args.json:
        print(json.dumps(result, ensure_ascii=False, separators=(",", ":")))
        return 0

    print(f"Created two demos with the same copy, two directions:")
    print(f"  A - {results_line(paths[0], PRESETS['a'])}")
    print(f"  B - {results_line(paths[1], PRESETS['b'])}")
    print("Next: keep the copy identical; adjust only the direction (CSS variables at the top of each file),")
    print("then ask the user via the structured question tool: this / that / something else.")
    return 0


def results_line(path: Path, preset: Dict[str, str]) -> str:
    return f"{path}  ({preset['label']})"


if __name__ == "__main__":
    sys.exit(main())
