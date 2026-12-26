#!/usr/bin/env python3
"""Safe, reversible MCP config helper (built for OpenCode's opencode.json layout).

Reads/writes the mcp block without touching anything else:
  local  server: {"type":"local","command":["npx","-y","pkg"],"enabled":true}
  remote server: {"type":"remote","url":"https://...","enabled":true}

Every change:
  1. backs up the config file to <file>.bak-understands-<timestamp>
  2. refuses to overwrite an existing server name unless --replace
  3. writes atomically
  4. prints the exact removal command

Config resolution: --config PATH  >  $OPENCODE_CONFIG  >  ./opencode.json
  >  ~/.config/opencode/opencode.json   (created at the global path if none exist)

Commands:
  python scripts/mcp_config.py list [--config PATH] [--json]
  python scripts/mcp_config.py add <name> --command "npx -y pkg" [--env K=V ...] [--config PATH] [--replace]
  python scripts/mcp_config.py add <name> --url "https://..." [--header "K: V" ...] [--config PATH] [--replace]
  python scripts/mcp_config.py remove <name> [--config PATH]
  python scripts/mcp_config.py restore <backup-file> [--config PATH]

Only prints server names/commands/urls, never header values or env values.
Python 3.8+, standard library only.
"""
from __future__ import annotations

import argparse
import json
import os
import shlex
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


def resolve_config(explicit: Optional[str]) -> Path:
    if explicit:
        return Path(explicit).expanduser()
    env_cfg = os.environ.get("OPENCODE_CONFIG")
    if env_cfg:
        return Path(env_cfg).expanduser()
    project = Path.cwd() / "opencode.json"
    if project.exists():
        return project
    return Path.home() / ".config" / "opencode" / "opencode.json"


def load_config(path: Path) -> Dict[str, Any]:
    if not path.exists():
        return {"$schema": "https://opencode.ai/config.json"}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as exc:
        raise ValueError(f"{path} is not valid JSON ({exc}). Edit it manually or fix the JSON first.")
    if not isinstance(data, dict):
        raise ValueError(f"{path} must contain a JSON object")
    return data


def backup(path: Path) -> Optional[Path]:
    if not path.exists():
        return None
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    target = path.with_name(f"{path.name}.bak-understands-{stamp}")
    counter = 1
    while target.exists():
        target = path.with_name(f"{path.name}.bak-understands-{stamp}-{counter}")
        counter += 1
    target.write_bytes(path.read_bytes())
    return target


def save_config(path: Path, data: Dict[str, Any]) -> Optional[Path]:
    backup_path = backup(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(str(tmp), str(path))
    return backup_path


def mcp_block(data: Dict[str, Any]) -> Dict[str, Any]:
    block = data.get("mcp")
    if block is None:
        block = {}
        data["mcp"] = block
    if not isinstance(block, dict):
        raise ValueError("existing 'mcp' key is not an object")
    return block


def add_local(path: Path, name: str, command: str, env: List[str], replace: bool) -> Tuple[Dict[str, Any], Optional[Path]]:
    data = load_config(path)
    block = mcp_block(data)
    if name in block and not replace:
        raise ValueError(f"MCP server {name!r} already exists (use --replace)")
    argv = shlex.split(command)
    if not argv:
        raise ValueError("--command is empty")
    entry: Dict[str, Any] = {"type": "local", "command": argv, "enabled": True}
    if env:
        environment: Dict[str, str] = {}
        for pair in env:
            if "=" not in pair:
                raise ValueError(f"--env expects KEY=VALUE, got {pair!r}")
            key, value = pair.split("=", 1)
            environment[key] = value
        entry["environment"] = environment
    block[name] = entry
    return data, save_config(path, data)


def add_remote(path: Path, name: str, url: str, headers: List[str], replace: bool) -> Tuple[Dict[str, Any], Optional[Path]]:
    data = load_config(path)
    block = mcp_block(data)
    if name in block and not replace:
        raise ValueError(f"MCP server {name!r} already exists (use --replace)")
    entry: Dict[str, Any] = {"type": "remote", "url": url, "enabled": True}
    if headers:
        header_map: Dict[str, str] = {}
        for pair in headers:
            if ":" not in pair:
                raise ValueError(f"--header expects 'Key: Value', got {pair!r}")
            key, value = pair.split(":", 1)
            header_map[key.strip()] = value.strip()
        entry["headers"] = header_map
    block[name] = entry
    return data, save_config(path, data)


def remove(path: Path, name: str) -> Tuple[Dict[str, Any], Optional[Path]]:
    data = load_config(path)
    block = mcp_block(data)
    if name not in block:
        raise ValueError(f"MCP server {name!r} not found")
    del block[name]
    return data, save_config(path, data)


def restore_config(path: Path, backup_path: Path) -> Optional[Path]:
    if not backup_path.exists() or not backup_path.is_file():
        raise ValueError(f"backup not found: {backup_path}")
    try:
        restored = json.loads(backup_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ValueError(f"backup is not valid JSON: {backup_path} ({exc})")
    if not isinstance(restored, dict):
        raise ValueError("backup must contain a JSON object")
    current_backup = backup(path) if path.exists() else None
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(restored, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(str(tmp), str(path))
    return current_backup


def public_view(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    block = data.get("mcp") if isinstance(data.get("mcp"), dict) else {}
    for name, entry in sorted(block.items()):
        if not isinstance(entry, dict):
            continue
        item: Dict[str, Any] = {"name": name, "type": entry.get("type", "?"), "enabled": bool(entry.get("enabled", True))}
        if entry.get("type") == "local":
            item["command"] = " ".join(str(part) for part in entry.get("command", []))
        if entry.get("type") == "remote":
            item["url"] = entry.get("url", "")
        out.append(item)
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Safely list/add/remove MCP servers in a JSON config (with backup).")
    parser.add_argument("--config", default=None, help="Config path (default: project opencode.json or ~/.config/opencode/opencode.json)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list")
    p_list.add_argument("--json", action="store_true")

    p_add = sub.add_parser("add")
    p_add.add_argument("name")
    group = p_add.add_mutually_exclusive_group(required=True)
    group.add_argument("--command", help="Local stdio server command, e.g. \"npx -y @modelcontextprotocol/server-everything\"")
    group.add_argument("--url", help="Remote MCP server URL")
    p_add.add_argument("--env", action="append", default=[], help="Local server env KEY=VALUE (repeatable)")
    p_add.add_argument("--header", action="append", default=[], help="Remote server header 'Key: Value' (repeatable)")
    p_add.add_argument("--replace", action="store_true")

    p_remove = sub.add_parser("remove")
    p_remove.add_argument("name")

    p_restore = sub.add_parser("restore")
    p_restore.add_argument("backup")

    args = parser.parse_args()
    path = resolve_config(args.config)

    try:
        if args.cmd == "list":
            data = load_config(path)
            servers = public_view(data)
            if args.json:
                print(json.dumps({"path": str(path), "servers": servers}, ensure_ascii=False, separators=(",", ":")))
            else:
                print(f"config: {path}")
                if not servers:
                    print("mcp servers: none")
                for s in servers:
                    detail = s.get("command") or s.get("url") or ""
                    print(f"  - {s['name']} [{s['type']}, {'enabled' if s['enabled'] else 'disabled'}] {detail}")
            return 0

        if args.cmd == "add":
            if args.command:
                data, backup_path = add_local(path, args.name, args.command, args.env, args.replace)
                kind = "local"
            else:
                data, backup_path = add_remote(path, args.name, args.url, args.header, args.replace)
                kind = "remote"
            print(f"Added {kind} MCP server {args.name!r} -> {path}")
            if backup_path:
                print(f"Backup: {backup_path}")
            print(f"Remove it with: python scripts/mcp_config.py remove {args.name}" + (f" --config \"{path}\"" if args.config else ""))
            print("Use --config only if you targeted a custom path. Verify in the host: reload the session and list MCP tools.")
            return 0

        if args.cmd == "remove":
            data, backup_path = remove(path, args.name)
            print(f"Removed MCP server {args.name!r} from {path}")
            if backup_path:
                print(f"Backup: {backup_path}")
            return 0

        if args.cmd == "restore":
            current_backup = restore_config(path, Path(args.backup).expanduser())
            print(f"Restored {path} from {args.backup}")
            if current_backup:
                print(f"Previous state saved at: {current_backup}")
            return 0
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"File error: {exc}", file=sys.stderr)
        return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
