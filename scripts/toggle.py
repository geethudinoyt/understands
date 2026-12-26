#!/usr/bin/env python3
"""Enable/disable the understands skill — a tiny on/off switch that survives sessions.

State file (compact JSON): ~/.understands/state.json  (or $UNDERSTANDS_HOME/state.json)
  {"enabled":false}

Usage:
  python scripts/toggle.py           # status (default)
  python scripts/toggle.py toggle    # flip on/off
  python scripts/toggle.py on
  python scripts/toggle.py off
  python scripts/toggle.py status

Env override: UNDERSTANDS_ENABLED=off forces off for the session.
In OpenCode, the /understands slash command calls `toggle`.
Python 3.8+, standard library only.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path


def state_path() -> Path:
    override = os.environ.get("UNDERSTANDS_HOME")
    base = Path(override).expanduser() if override else Path.home() / ".understands"
    return base / "state.json"


def is_enabled() -> bool:
    env = os.environ.get("UNDERSTANDS_ENABLED", "").lower()
    if env in ("off", "0", "false", "no"):
        return False
    path = state_path()
    if not path.exists():
        return True
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return True
    if not isinstance(data, dict):
        return True
    return bool(data.get("enabled", True))


def set_enabled(enabled: bool) -> bool:
    path = state_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps({"enabled": bool(enabled)}, separators=(",", ":")) + "\n", encoding="utf-8")
    os.replace(str(tmp), str(path))
    return bool(enabled)


def label(enabled: bool) -> str:
    return "understands: on" if enabled else "understands: off"


def main() -> int:
    parser = argparse.ArgumentParser(description="Toggle the understands skill on/off.")
    parser.add_argument("action", nargs="?", default="status", choices=["status", "toggle", "on", "off"])
    args = parser.parse_args()

    if args.action == "status":
        enabled = is_enabled()
    elif args.action == "on":
        enabled = set_enabled(True)
    elif args.action == "off":
        enabled = set_enabled(False)
    else:
        enabled = set_enabled(not is_enabled())

    print(label(enabled))
    return 0


if __name__ == "__main__":
    sys.exit(main())
