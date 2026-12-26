#!/usr/bin/env python3
"""Tiny project notebook for the understands skill.

One small markdown file per project: `.understands/project.md` in the repo root.
It carries current project state across sessions (goal, chosen direction,
decisions, research ledger, open questions) - NOT user memory and NOT prompts.
Keep it under ~2 KB; `show`/`compact` report size.

Commands:
  python scripts/notebook.py init [--force]
  python scripts/notebook.py show
  python scripts/notebook.py compact
  python scripts/notebook.py path

Python 3.8+, standard library only.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "templates" / "project.md"
DIRNAME = ".understands"
FILENAME = "project.md"
SIZE_LIMIT = 2048


def notebook_path() -> Path:
    return Path.cwd() / DIRNAME / FILENAME


def init(force: bool = False) -> Path:
    path = notebook_path()
    if path.exists() and not force:
        raise FileExistsError(f"{path} exists (use --force to overwrite)")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEMPLATE.read_text(encoding="utf-8"), encoding="utf-8")
    return path


def compact_text(text: str) -> str:
    lines = []
    blank = 0
    for raw in text.replace("\r\n", "\n").split("\n"):
        line = raw.rstrip()
        if line == "":
            blank += 1
            if blank > 1:
                continue
            lines.append("")
        else:
            blank = 0
            lines.append(line)
    out = "\n".join(lines).strip("\n") + "\n"
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Project notebook (.understands/project.md) helper.")
    parser.add_argument("action", nargs="?", default="show", choices=["init", "show", "compact", "path"])
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    path = notebook_path()
    if args.action == "init":
        try:
            created = init(force=args.force)
        except FileExistsError as exc:
            print(f"{exc}. Use --force to overwrite.", file=sys.stderr)
            return 2
        print(f"Created project notebook -> {created}")
        return 0

    if args.action == "path":
        print(str(path))
        return 0

    if args.action == "show":
        if not path.exists():
            print(f"No project notebook at {path} (create with: python scripts/notebook.py init)")
            return 1
        text = path.read_text(encoding="utf-8")
        size = path.stat().st_size
        print(text.rstrip())
        warn = " - over limit, trim it with compact" if size > SIZE_LIMIT else ""
        print(f"\n[notebook: {size} bytes, limit {SIZE_LIMIT}{warn}]")
        return 0

    # compact
    if not path.exists():
        print(f"No project notebook at {path} (create with: python scripts/notebook.py init)")
        return 1
    before = path.stat().st_size
    text = path.read_text(encoding="utf-8")
    new = compact_text(text)
    path.write_text(new, encoding="utf-8")
    after = path.stat().st_size
    warn = " - still over limit; trim resolved items" if after > SIZE_LIMIT else ""
    print(f"compacted {path}: {before} -> {after} bytes (saved {max(0, before - after)}){warn}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
