#!/usr/bin/env python3
"""Enable/disable the understands skill, plus install policy and budget mode.

State file (compact JSON): ~/.understands/state.json  (or $UNDERSTANDS_HOME/state.json)
  {"enabled":true}
  {"enabled":true,"install_policy":"auto-low-risk"}
  {"enabled":true,"mode":"quick"}

Commands:
  python scripts/toggle.py                  # status (default)
  python scripts/toggle.py toggle|on|off    # flip / set on / set off
  python scripts/toggle.py policy [ask|auto-low-risk]
  python scripts/toggle.py mode [standard|quick]

- install_policy:
    ask (default)   - always ask before installing any tool/skill/MCP
    auto-low-risk   - may install WITHOUT asking only when the candidate is free,
                      open-source, runs locally, needs no account/API key, uses a
                      standard package manager, and is easily reversible. Anything
                      paid / cloud / credentialed / unknown still asks.
- mode:
    standard (default) - normal research budgets (research 2, UI 4, capability 3)
    quick              - tighter budgets (research 1, UI 2, capability 1)

Env overrides: UNDERSTANDS_ENABLED=off forces off for the session.
In OpenCode, the /understands slash command calls `toggle`.
Python 3.8+, standard library only.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any, Dict

INSTALL_POLICIES = ("ask", "auto-low-risk")
BUDGET_MODES = ("standard", "quick")


def state_path() -> Path:
    override = os.environ.get("UNDERSTANDS_HOME")
    base = Path(override).expanduser() if override else Path.home() / ".understands"
    return base / "state.json"


def _read_state() -> Dict[str, Any]:
    path = state_path()
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def _write_state(state: Dict[str, Any]) -> None:
    path = state_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(state, separators=(",", ":")) + "\n", encoding="utf-8")
    os.replace(str(tmp), str(path))


def is_enabled() -> bool:
    env = os.environ.get("UNDERSTANDS_ENABLED", "").lower()
    if env in ("off", "0", "false", "no"):
        return False
    data = _read_state()
    return bool(data.get("enabled", True))


def set_enabled(enabled: bool) -> bool:
    state = _read_state()
    state["enabled"] = bool(enabled)
    _write_state(state)
    return bool(enabled)


def get_install_policy() -> str:
    value = str(_read_state().get("install_policy", "ask"))
    return value if value in INSTALL_POLICIES else "ask"


def set_install_policy(policy: str) -> str:
    if policy not in INSTALL_POLICIES:
        raise ValueError(f"install policy must be one of: {', '.join(INSTALL_POLICIES)}")
    state = _read_state()
    state["install_policy"] = policy
    _write_state(state)
    return policy


def get_mode() -> str:
    value = str(_read_state().get("mode", "standard"))
    return value if value in BUDGET_MODES else "standard"


def set_mode(mode: str) -> str:
    if mode not in BUDGET_MODES:
        raise ValueError(f"mode must be one of: {', '.join(BUDGET_MODES)}")
    state = _read_state()
    state["mode"] = mode
    _write_state(state)
    return mode


def label(enabled: bool) -> str:
    return "understands: on" if enabled else "understands: off"


def main() -> int:
    parser = argparse.ArgumentParser(description="Toggle the understands skill, install policy, and budget mode.")
    parser.add_argument("action", nargs="?", default="status", choices=["status", "toggle", "on", "off", "policy", "mode"])
    parser.add_argument("value", nargs="?", default=None)
    args = parser.parse_args()

    if args.action == "status":
        print(label(is_enabled()))
    elif args.action == "on":
        print(label(set_enabled(True)))
    elif args.action == "off":
        print(label(set_enabled(False)))
    elif args.action == "toggle":
        print(label(set_enabled(not is_enabled())))
    elif args.action == "policy":
        if args.value is None:
            print(f"install-policy: {get_install_policy()}")
        else:
            try:
                print(f"install-policy: {set_install_policy(args.value)}")
            except ValueError as exc:
                print(str(exc), file=sys.stderr)
                return 2
    elif args.action == "mode":
        if args.value is None:
            print(f"budget-mode: {get_mode()}")
        else:
            try:
                print(f"budget-mode: {set_mode(args.value)}")
            except ValueError as exc:
                print(str(exc), file=sys.stderr)
                return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
