#!/usr/bin/env python3
"""Local preference memory for the intent-translator skill.

Commands:
  resolve <term> [--domain D] [--scope project|global|all] [--json]
  set <term> --means M [--means M ...] [--avoid A ...] [--domain D]
             [--evidence E] [--confidence 0.9] [--scope project|global]
  list [--json]
  forget <term> [--domain D] [--scope project|global|all]
  path

Storage (project overrides global):
  global  : ~/.intent-translator/preferences.json  (or $INTENT_TRANSLATOR_HOME)
  project : .intent-translator/preferences.json    (in current working directory)

Python 3.8+, standard library only. Set INTENT_TRANSLATOR_MEMORY=off to disable.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import date
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

VERSION = 1
DISABLED = os.environ.get("INTENT_TRANSLATOR_MEMORY", "").lower() in ("off", "0", "false", "no")


def global_dir() -> Path:
    override = os.environ.get("INTENT_TRANSLATOR_HOME")
    if override:
        return Path(override).expanduser()
    return Path.home() / ".intent-translator"


def global_path() -> Path:
    return global_dir() / "preferences.json"


def project_path() -> Path:
    return Path.cwd() / ".intent-translator" / "preferences.json"


def empty_store() -> Dict[str, Any]:
    return {"version": VERSION, "entries": []}


def load(path: Path) -> Dict[str, Any]:
    if not path.exists():
        return empty_store()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return empty_store()
    if not isinstance(data, dict) or not isinstance(data.get("entries"), list):
        return empty_store()
    data.setdefault("version", VERSION)
    return data


def save(path: Path, store: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(store, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(str(tmp), str(path))


def norm(value: str) -> str:
    return " ".join(str(value).lower().strip().split())


def today() -> str:
    return date.today().isoformat()


def domain_matches(entry: Dict[str, Any], domain: Optional[str]) -> bool:
    if not domain:
        return True
    entry_domain = norm(entry.get("domain", ""))
    return entry_domain == "" or entry_domain == norm(domain)


def find_entries(store: Dict[str, Any], term: str, domain: Optional[str]) -> List[Dict[str, Any]]:
    wanted = norm(term)
    out = []
    for entry in store["entries"]:
        if isinstance(entry, dict) and norm(entry.get("term", "")) == wanted and domain_matches(entry, domain):
            out.append(entry)
    return out


def unique(values: Iterable[str]) -> List[str]:
    seen = set()
    out: List[str] = []
    for value in values:
        value = str(value).strip()
        if value and value.lower() not in seen:
            seen.add(value.lower())
            out.append(value)
    return out


def merged_results(scope_filter: str) -> List[Tuple[str, Dict[str, Any]]]:
    """Return (scope, entry) pairs, project entries first; de-dupe same term+domain (project wins)."""
    stores: List[Tuple[str, Dict[str, Any]]] = []
    if scope_filter in ("all", "project"):
        stores.append(("project", load(project_path())))
    if scope_filter in ("all", "global"):
        stores.append(("global", load(global_path())))

    out: List[Tuple[str, Dict[str, Any]]] = []
    seen_keys = set()
    for scope, store in stores:
        for entry in store["entries"]:
            if not isinstance(entry, dict):
                continue
            key = (norm(entry.get("term", "")), norm(entry.get("domain", "")))
            if scope_filter == "all" and key in seen_keys:
                continue  # project entry shadows the same term+domain in global
            seen_keys.add(key)
            out.append((scope, entry))
    out.sort(key=lambda item: (-float(item[1].get("confidence", 0) or 0), str(item[1].get("term", ""))))
    return out


def cmd_resolve(args: argparse.Namespace) -> int:
    results: List[Dict[str, Any]] = []
    for scope, entry in merged_results(args.scope):
        if norm(entry.get("term", "")) != norm(args.term):
            continue
        if not domain_matches(entry, args.domain):
            continue
        results.append({"scope": scope, **entry})

    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
        return 0

    if not results:
        print(f"No saved preference for {args.term!r}" + (f" in domain {args.domain!r}" if args.domain else "") + ".")
        return 1

    for entry in results:
        scope = entry.pop("scope", "global")
        print(f"[{scope}] {entry.get('term')}" + (f" ({entry['domain']})" if entry.get("domain") else ""))
        for means in entry.get("means", []):
            print(f"  means: {means}")
        for avoid in entry.get("avoid", []):
            print(f"  avoid: {avoid}")
        if entry.get("evidence"):
            print(f"  evidence: {entry['evidence']}")
        print(f"  confidence: {entry.get('confidence', 0.8)}  updated: {entry.get('updated', '?')}")
    return 0


def cmd_set(args: argparse.Namespace) -> int:
    if DISABLED:
        print("Memory is disabled (INTENT_TRANSLATOR_MEMORY=off).", file=sys.stderr)
        return 2

    scope = args.scope
    path = project_path() if scope == "project" else global_path()
    store = load(path)

    term = args.term.strip()
    if not term:
        print("Term must not be empty.", file=sys.stderr)
        return 2
    if not args.means:
        print("At least one --means is required.", file=sys.stderr)
        return 2

    domain = (args.domain or "").strip().lower()
    now = today()
    existing: Optional[Dict[str, Any]] = None
    for entry in store["entries"]:
        if (
            isinstance(entry, dict)
            and norm(entry.get("term", "")) == norm(term)
            and norm(entry.get("domain", "")) == norm(domain)
        ):
            existing = entry
            break

    if existing is None:
        existing = {
            "term": term,
            "domain": domain,
            "scope": scope,
            "means": [],
            "avoid": [],
            "evidence": args.evidence or "",
            "confidence": float(args.confidence),
            "added": now,
            "updated": now,
        }
        store["entries"].append(existing)
    else:
        if args.evidence:
            existing["evidence"] = args.evidence
        if args.confidence is not None:
            existing["confidence"] = float(args.confidence)
        existing["updated"] = now
        existing.setdefault("scope", scope)

    existing["means"] = unique(list(existing.get("means", [])) + list(args.means))
    existing["avoid"] = unique(list(existing.get("avoid", [])) + list(args.avoid or []))

    save(path, store)
    print(f"Saved {term!r} ({scope}" + (f", {domain}" if domain else "") + f") -> {path}")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    pairs = merged_results(args.scope)
    if args.json:
        print(json.dumps([{"scope": scope, **entry} for scope, entry in pairs], indent=2, ensure_ascii=False))
        return 0
    if not pairs:
        print("No preferences saved yet.")
        return 0
    for scope, entry in pairs:
        domain = f" ({entry['domain']})" if entry.get("domain") else ""
        print(f"[{scope}] {entry.get('term')}{domain}")
        for means in entry.get("means", []):
            print(f"  means: {means}")
        for avoid in entry.get("avoid", []):
            print(f"  avoid: {avoid}")
    return 0


def cmd_forget(args: argparse.Namespace) -> int:
    if DISABLED:
        print("Memory is disabled (INTENT_TRANSLATOR_MEMORY=off).", file=sys.stderr)
        return 2

    targets: List[Tuple[str, Path]] = []
    if args.scope in ("all", "project"):
        targets.append(("project", project_path()))
    if args.scope in ("all", "global"):
        targets.append(("global", global_path()))

    removed = 0
    for scope, path in targets:
        if not path.exists():
            continue
        store = load(path)
        before = len(store["entries"])
        store["entries"] = [
            entry
            for entry in store["entries"]
            if not (
                isinstance(entry, dict)
                and norm(entry.get("term", "")) == norm(args.term)
                and (not args.domain or norm(entry.get("domain", "")) == norm(args.domain))
            )
        ]
        removed += before - len(store["entries"])
        if before != len(store["entries"]):
            save(path, store)
    print(f"Removed {removed} entr{'y' if removed == 1 else 'ies'} for {args.term!r}.")
    return 0 if removed else 1


def cmd_path(_args: argparse.Namespace) -> int:
    print(f"project: {project_path()}")
    print(f"global:  {global_path()}")
    print(f"enabled: {not DISABLED}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Local preference memory for intent-translator.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_resolve = sub.add_parser("resolve", help="Look up what the user means by a term.")
    p_resolve.add_argument("term")
    p_resolve.add_argument("--domain", default="")
    p_resolve.add_argument("--scope", choices=["all", "project", "global"], default="all")
    p_resolve.add_argument("--json", action="store_true")
    p_resolve.set_defaults(func=cmd_resolve)

    p_set = sub.add_parser("set", help="Record a confirmed/corrected meaning.")
    p_set.add_argument("term")
    p_set.add_argument("--means", action="append", required=True)
    p_set.add_argument("--avoid", action="append", default=[])
    p_set.add_argument("--domain", default="")
    p_set.add_argument("--evidence", default="")
    p_set.add_argument("--confidence", type=float, default=0.9)
    p_set.add_argument("--scope", choices=["project", "global"], default="global")
    p_set.set_defaults(func=cmd_set)

    p_list = sub.add_parser("list", help="List saved preferences.")
    p_list.add_argument("--scope", choices=["all", "project", "global"], default="all")
    p_list.add_argument("--json", action="store_true")
    p_list.set_defaults(func=cmd_list)

    p_forget = sub.add_parser("forget", help="Delete saved preferences for a term.")
    p_forget.add_argument("term")
    p_forget.add_argument("--domain", default="")
    p_forget.add_argument("--scope", choices=["all", "project", "global"], default="all")
    p_forget.set_defaults(func=cmd_forget)

    p_path = sub.add_parser("path", help="Show where memory lives.")
    p_path.set_defaults(func=cmd_path)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
