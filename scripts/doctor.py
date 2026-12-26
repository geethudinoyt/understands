#!/usr/bin/env python3
"""What does this machine already have? (for the understands capability flow)

Reports local capabilities without installing anything or printing secrets:
  - executables on PATH (git, node, ffmpeg, yt-dlp, ...)
  - importable Python modules (requests, bs4, playwright, yt_dlp, ...)
  - MCP config files found (counts only, never values)
  - project notebook presence

Usage:
  python scripts/doctor.py
  python scripts/doctor.py --json
  python scripts/doctor.py --missing      # only what is missing

Python 3.8+, standard library only.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import os
import shutil
import sys
from pathlib import Path
from typing import Any, Dict, List

EXECUTABLES = [
    "git", "node", "npm", "npx", "bun", "python", "python3", "ffmpeg", "ffprobe",
    "yt-dlp", "gh", "curl", "magick", "convert", "sox", "pandoc", "tesseract",
    "playwright", "opencode", "claude", "codex",
]

PY_MODULES = [
    "requests", "bs4", "playwright", "PIL", "yt_dlp", "openpyxl", "pandas",
    "docx", "pypdf", "faster_whisper", "pytesseract", "numpy", "matplotlib",
]


def _which(name: str) -> bool:
    try:
        return shutil.which(name) is not None
    except Exception:
        return False


def _has_module(name: str) -> bool:
    try:
        return importlib.util.find_spec(name) is not None
    except Exception:
        return False


def _mcp_config_candidates() -> List[Path]:
    project = Path.cwd()
    home = Path.home()
    candidates: List[Path] = []
    env_cfg = os.environ.get("OPENCODE_CONFIG")
    if env_cfg:
        candidates.append(Path(env_cfg).expanduser())
    candidates += [
        project / "opencode.json",
        project / ".opencode" / "opencode.json",
        home / ".config" / "opencode" / "opencode.json",
        project / ".mcp.json",
        project / ".cursor" / "mcp.json",
        home / ".claude.json",
    ]
    seen = set()
    out: List[Path] = []
    for path in candidates:
        key = str(path)
        if key not in seen:
            seen.add(key)
            out.append(path)
    return out


def _count_servers(path: Path) -> int:
    try:
        text = path.read_text(encoding="utf-8")
        data = json.loads(text)
    except (OSError, ValueError):
        return 0
    if not isinstance(data, dict):
        return 0
    for key in ("mcp", "mcpServers"):
        block = data.get(key)
        if isinstance(block, dict):
            return len(block)
    return 0


def collect() -> Dict[str, Any]:
    executables = {name: _which(name) for name in EXECUTABLES}
    modules = {name: _has_module(name) for name in PY_MODULES}

    configs: List[Dict[str, Any]] = []
    for path in _mcp_config_candidates():
        if path.exists() and path.is_file():
            try:
                size = path.stat().st_size
            except OSError:
                size = 0
            configs.append({
                "path": str(path),
                "servers": _count_servers(path),
                "bytes": size,
            })

    notebook = Path.cwd() / ".understands" / "project.md"
    notebook_info = {"exists": notebook.exists(), "bytes": notebook.stat().st_size} if notebook.exists() else {"exists": False, "bytes": 0}

    return {
        "python": sys.version.split()[0],
        "executables": executables,
        "python_modules": modules,
        "mcp_configs": configs,
        "notebook": notebook_info,
    }


def render_text(data: Dict[str, Any], missing_only: bool = False) -> str:
    ex = data["executables"]
    mods = data["python_modules"]
    found_ex = [k for k, v in ex.items() if v]
    missing_ex = [k for k, v in ex.items() if not v]
    found_mod = [k for k, v in mods.items() if v]
    missing_mod = [k for k, v in mods.items() if not v]

    lines = [f"understands doctor - python {data['python']}"]
    if missing_only:
        lines.append("missing executables: " + (", ".join(missing_ex) if missing_ex else "none"))
        lines.append("missing python modules: " + (", ".join(missing_mod) if missing_mod else "none"))
    else:
        lines.append("executables found: " + (", ".join(found_ex) if found_ex else "none"))
        lines.append("executables missing: " + (", ".join(missing_ex) if missing_ex else "none"))
        lines.append("python modules found: " + (", ".join(found_mod) if found_mod else "none"))
        lines.append("python modules missing: " + (", ".join(missing_mod) if missing_mod else "none"))

    if data["mcp_configs"]:
        for cfg in data["mcp_configs"]:
            lines.append(f"mcp config: {cfg['path']} ({cfg['servers']} configured)")
    else:
        lines.append("mcp config: none found")
    lines.append("project notebook: " + ("present" if data["notebook"]["exists"] else "none"))
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Report locally available tools/modules and MCP configs (read-only).")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--missing", action="store_true", help="Only show what is missing.")
    args = parser.parse_args()

    data = collect()
    if args.json:
        print(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    else:
        print(render_text(data, missing_only=args.missing))
    return 0


if __name__ == "__main__":
    sys.exit(main())
