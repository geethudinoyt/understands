#!/usr/bin/env python3
"""Blank-canvas demo scaffold for the understands skill.

Creates N small, unstyled HTML files (default 2) with the SAME copy and NO baked
theme — so the agent designs genuinely different directions from its research
instead of picking from preset looks.

    python scripts/demo.py "A headline that says the thing"
    python scripts/demo.py "Title" --subtitle "Copy" --count 3 --out demos

Outputs (default ./demos/): demo-a.html, demo-b.html (demo-c.html, ...)

Nothing visual is preset: no palette, no fonts, no layout direction. The
direction must come from reference research for this brief (ui-craft.md).
The wireframe exists only to carry identical copy, filenames and accessibility
basics. Designing the two/three directions is the agent's job.

Python 3.8+, standard library only.
"""
from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path
from typing import Dict, List

TEMPLATE = Path(__file__).resolve().parent.parent / "templates" / "demo.html"
LETTERS = "abcdefgh"

DEFAULT_COPY: Dict[str, str] = {
    "brand": "Brand",
    "eyebrow": "Eyebrow",
    "title": "A headline that says the thing",
    "subtitle": "One sentence that says what this is and who it is for.",
    "cta_primary": "Primary action",
    "cta_secondary": "Secondary action",
    "feature1": "First point",
    "feature1_text": "What changes for the user.",
    "feature2": "Second point",
    "feature2_text": "What makes this different.",
    "feature3": "Third point",
    "feature3_text": "The detail that earns trust.",
    "footer": "Footer line.",
}


def render(copy: Dict[str, str]) -> str:
    template = TEMPLATE.read_text(encoding="utf-8")
    out = template
    for key, value in copy.items():
        out = out.replace("{{" + key + "}}", html.escape(str(value), quote=True))
    return out


def build(title: str = "", subtitle: str = "", out_dir: str = "demos", force: bool = False, count: int = 2) -> List[Path]:
    if count < 1 or count > len(LETTERS):
        raise ValueError(f"count must be between 1 and {len(LETTERS)}")

    copy = dict(DEFAULT_COPY)
    if title.strip():
        copy["title"] = title.strip()
    if subtitle.strip():
        copy["subtitle"] = subtitle.strip()

    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    files = [out / f"demo-{LETTERS[i]}.html" for i in range(count)]
    for path in files:
        if path.exists() and not force:
            raise FileExistsError(f"{path} exists (use --force to overwrite)")

    content = render(copy)
    for path in files:
        path.write_text(content, encoding="utf-8")
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description="Create blank demo files with the same copy and no baked style.")
    parser.add_argument("title", nargs="?", default="", help="Headline copy used in every demo (default if omitted).")
    parser.add_argument("--subtitle", default="", help="Subtitle copy used in every demo.")
    parser.add_argument("--out", default="demos", help="Output directory (default: ./demos).")
    parser.add_argument("--count", type=int, default=2, help="Number of blank demos to create (default 2; max 8).")
    parser.add_argument("--force", action="store_true", help="Overwrite existing demo files.")
    parser.add_argument("--json", action="store_true", help="Print a compact JSON result.")
    args = parser.parse_args()

    try:
        paths = build(title=args.title, subtitle=args.subtitle, out_dir=args.out, force=args.force, count=args.count)
    except (FileExistsError, ValueError) as exc:
        print(f"{exc}. Use --force to overwrite." if isinstance(exc, FileExistsError) else str(exc), file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps({"count": len(paths), "files": [str(p) for p in paths]}, ensure_ascii=False, separators=(",", ":")))
        return 0

    print(f"Created {len(paths)} blank demo files with the same copy (no theme baked in):")
    for path in paths:
        print(f"  - {path}")
    print("Design each as a DIFFERENT direction chosen from your research for this brief (ui-craft.md).")
    print("Fill in HTML + CSS yourself; keep the copy identical. Do not ship this wireframe unstyled.")
    print("Then ask via the structured question tool: this / that / try again / something else.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
