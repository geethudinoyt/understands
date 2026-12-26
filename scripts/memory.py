#!/usr/bin/env python3
"""Local memory for the understands skill.

Memory stores ONLY what the agent has learned about this user — never prompts,
never chats, never transcripts:
  - kind=meaning    (default) what a fuzzy word means to them ("colorful" → ...)
  - kind=preference confirmed working-style preferences ("show two demos first")
Both are tiny, structured, evidence-only, and auto-capped.

Commands:
  resolve <term> [--domain D] [--kind meaning|preference] [--scope ...] [--json]
  set <term> --means M [--means M ...] [--avoid A ...] [--domain D]
             [--evidence E] [--confidence 0.9] [--kind meaning|preference] [--scope ...]
  list [--kind ...] [--json]
  profile [--json]                 alias for: list --kind preference
  compact                          prune + rewrite compacted memory, print byte savings
  forget <term> [--domain D] [--scope project|global|all]
  stats
  path

Storage (project overrides global, both compact JSON):
  global  : ~/.understands/preferences.json   (or $UNDERSTANDS_HOME)
  project : .understands/preferences.json     (in current working directory)

Hard caps keep memory tiny (200 entries/file, 3 means, 3 avoid, 140/120 chars),
so it can never grow to gigabytes. For shared/cross-device storage, point
UNDERSTANDS_HOME at a user-chosen synced folder/repo — ask the user; never
exfiltrate memory on your own.

Python 3.8+, standard library only. Set UNDERSTANDS_MEMORY=off to disable writes.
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

# Size budget: memory must stay tiny.
MAX_ENTRIES = 200      # per file; oldest/lowest-confidence entries are pruned on set
MAX_MEANS = 3          # meanings kept per term
MAX_AVOID = 3          # "not this" notes kept per term
MAX_TEXT = 140         # chars per meaning / avoid note
MAX_EVIDENCE = 120     # chars for the user's own words

def is_disabled() -> bool:
    return os.environ.get("UNDERSTANDS_MEMORY", "").lower() in ("off", "0", "false", "no")


def global_dir() -> Path:
    override = os.environ.get("UNDERSTANDS_HOME")
    if override:
        return Path(override).expanduser()
    return Path.home() / ".understands"


def global_path() -> Path:
    return global_dir() / "preferences.json"


def project_path() -> Path:
    return Path.cwd() / ".understands" / "preferences.json"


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
    """Write compact JSON (one line) so the file stays as small as possible."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    payload = json.dumps(store, ensure_ascii=False, separators=(",", ":")) + "\n"
    tmp.write_text(payload, encoding="utf-8")
    os.replace(str(tmp), str(path))


def norm(value: Any) -> str:
    return " ".join(str(value).lower().strip().split())


def clip(value: Any, limit: int) -> str:
    text = " ".join(str(value).split())
    if len(text) <= limit:
        return text
    return text[: max(0, limit - 3)].rstrip() + "..."


def today() -> str:
    return date.today().isoformat()


def unique(values: Iterable[str], limit: int) -> List[str]:
    seen = set()
    out: List[str] = []
    for value in values:
        value = clip(value, MAX_TEXT)
        key = value.lower()
        if value and key not in seen:
            seen.add(key)
            out.append(value)
    return out[-limit:]


def domain_matches(entry: Dict[str, Any], domain: Optional[str]) -> bool:
    if not domain:
        return True
    entry_domain = norm(entry.get("domain", ""))
    return entry_domain == "" or entry_domain == norm(domain)


def entry_kind(entry: Dict[str, Any]) -> str:
    return str(entry.get("kind", "meaning") or "meaning")


def kind_matches(entry: Dict[str, Any], kind: Optional[str]) -> bool:
    return not kind or entry_kind(entry) == kind


def prune(store: Dict[str, Any]) -> int:
    """Keep the store under MAX_ENTRIES: higher confidence + newer first."""
    entries = [e for e in store["entries"] if isinstance(e, dict) and e.get("term")]
    removed = max(0, len(entries) - MAX_ENTRIES)
    if removed:
        entries.sort(key=lambda e: (-float(e.get("confidence", 0) or 0), str(e.get("updated", ""))), reverse=False)
        entries = entries[:MAX_ENTRIES]
    entries.sort(key=lambda e: (norm(e.get("term", "")), norm(e.get("domain", ""))))
    store["entries"] = entries
    return removed


def merged_results(scope_filter: str) -> List[Tuple[str, Dict[str, Any]]]:
    """Return (scope, entry) with project entries shadowing same term+domain in global."""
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
                continue  # project entry wins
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
        if not kind_matches(entry, getattr(args, "kind", None)):
            continue
        results.append({"scope": scope, **entry})

    if args.json:
        print(json.dumps(results, ensure_ascii=False, separators=(",", ":")))
        return 0

    if not results:
        print(f"No saved meaning for {args.term!r}" + (f" in domain {args.domain!r}" if args.domain else "") + ".")
        return 1

    for entry in results[:5]:
        scope = entry.get("scope", "global")
        domain = f" ({entry['domain']})" if entry.get("domain") else ""
        tag = " [preference]" if entry_kind(entry) == "preference" else ""
        print(f"[{scope}] {entry.get('term')}{domain}{tag}")
        for means in entry.get("means", []):
            print(f"  means: {means}")
        for avoid in entry.get("avoid", []):
            print(f"  avoid: {avoid}")
        meta = f"  confidence: {entry.get('confidence', 0.9)} | updated: {entry.get('updated', '?')}"
        if entry.get("evidence"):
            meta += f" | evidence: {entry['evidence']}"
        print(meta)
    return 0


def cmd_set(args: argparse.Namespace) -> int:
    if is_disabled():
        print("Memory is disabled (UNDERSTANDS_MEMORY=off).", file=sys.stderr)
        return 2

    scope = args.scope
    path = project_path() if scope == "project" else global_path()
    store = load(path)

    term = clip(args.term, 60)
    if not term:
        print("Term must not be empty.", file=sys.stderr)
        return 2
    if not args.means:
        print("At least one --means is required.", file=sys.stderr)
        return 2

    domain = norm(args.domain or "")
    kind = getattr(args, "kind", "meaning") or "meaning"
    if kind not in ("meaning", "preference"):
        print("--kind must be 'meaning' or 'preference'.", file=sys.stderr)
        return 2
    now = today()
    existing: Optional[Dict[str, Any]] = None
    for entry in store["entries"]:
        if (
            isinstance(entry, dict)
            and norm(entry.get("term", "")) == norm(term)
            and norm(entry.get("domain", "")) == norm(domain)
            and entry_kind(entry) == kind
        ):
            existing = entry
            break

    if existing is None:
        existing = {"term": term, "means": [], "confidence": 0.9, "updated": now}
        store["entries"].append(existing)

    if kind == "preference":
        existing["kind"] = "preference"
    else:
        existing.pop("kind", None)

    if domain:
        existing["domain"] = domain
    else:
        existing.pop("domain", None)

    existing["means"] = unique(list(existing.get("means", [])) + list(args.means), MAX_MEANS)

    avoids = unique(list(existing.get("avoid", [])) + list(args.avoid or []), MAX_AVOID)
    if avoids:
        existing["avoid"] = avoids
    else:
        existing.pop("avoid", None)

    evidence = clip(args.evidence or existing.get("evidence", ""), MAX_EVIDENCE)
    if evidence:
        existing["evidence"] = evidence
    else:
        existing.pop("evidence", None)

    try:
        confidence = float(args.confidence)
    except (TypeError, ValueError):
        confidence = 0.9
    existing["confidence"] = round(min(1.0, max(0.0, confidence)), 2)
    existing["updated"] = now

    removed = prune(store)
    save(path, store)
    msg = f"Saved {term!r} ({scope}" + (f", {domain}" if domain else "") + f") -> {path}"
    if removed:
        msg += f" (pruned {removed} oldest entries)"
    print(msg)
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    kind = getattr(args, "kind", None)
    pairs = [(scope, entry) for scope, entry in merged_results(args.scope) if kind_matches(entry, kind)]
    if args.json:
        print(json.dumps([{"scope": scope, **entry} for scope, entry in pairs], ensure_ascii=False, separators=(",", ":")))
        return 0
    if not pairs:
        print("No working-style preferences saved yet." if kind == "preference" else "No meanings saved yet.")
        return 0
    for scope, entry in pairs:
        domain = f" ({entry['domain']})" if entry.get("domain") else ""
        tag = " [preference]" if entry_kind(entry) == "preference" else ""
        print(f"[{scope}] {entry.get('term')}{domain}{tag}")
        for means in entry.get("means", []):
            print(f"  means: {means}")
        for avoid in entry.get("avoid", []):
            print(f"  avoid: {avoid}")
    return 0


def cmd_profile(args: argparse.Namespace) -> int:
    return cmd_list(argparse.Namespace(scope=getattr(args, "scope", "all"), json=args.json, kind="preference"))


def cmd_compact(_args: argparse.Namespace) -> int:
    for label, path in (("project", project_path()), ("global", global_path())):
        if not path.exists():
            continue
        before = path.stat().st_size
        store = load(path)
        removed = prune(store)
        save(path, store)
        after = path.stat().st_size
        saved = max(0, before - after)
        extra = f", pruned {removed}" if removed else ""
        print(f"{label}: {before} -> {after} bytes (saved {saved}{extra}) -> {path}")
    print("Memory is already compact by design; caps prevent large growth.")
    return 0


def cmd_forget(args: argparse.Namespace) -> int:
    if is_disabled():
        print("Memory is disabled (UNDERSTANDS_MEMORY=off).", file=sys.stderr)
        return 2

    targets: List[Tuple[str, Path]] = []
    if args.scope in ("all", "project"):
        targets.append(("project", project_path()))
    if args.scope in ("all", "global"):
        targets.append(("global", global_path()))

    removed = 0
    for _scope, path in targets:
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


def cmd_stats(_args: argparse.Namespace) -> int:
    for label, path in (("project", project_path()), ("global", global_path())):
        if path.exists():
            data = load(path)
            size = path.stat().st_size
            print(f"{label}: {len(data['entries'])} entries, {size} bytes ({size / 1024:.1f} KB) -> {path}")
        else:
            print(f"{label}: 0 entries (not created yet) -> {path}")
    print(f"limits: {MAX_ENTRIES} entries/file, {MAX_MEANS} meanings, {MAX_AVOID} avoid, {MAX_TEXT} chars, compact JSON")
    print(f"enabled: {not is_disabled()}")
    return 0


def cmd_path(_args: argparse.Namespace) -> int:
    print(f"project: {project_path()}")
    print(f"global:  {global_path()}")
    print(f"enabled: {not is_disabled()}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Tiny local meaning-memory for understands (preferences, not prompts).")
    sub = parser.add_subparsers(dest="command", required=True)

    p_resolve = sub.add_parser("resolve", help="Look up what the user means by a term.")
    p_resolve.add_argument("term")
    p_resolve.add_argument("--domain", default="")
    p_resolve.add_argument("--kind", choices=["meaning", "preference"], default=None)
    p_resolve.add_argument("--scope", choices=["all", "project", "global"], default="all")
    p_resolve.add_argument("--json", action="store_true")
    p_resolve.set_defaults(func=cmd_resolve)

    p_set = sub.add_parser("set", help="Record a confirmed/corrected meaning or working-style preference.")
    p_set.add_argument("term")
    p_set.add_argument("--means", action="append", required=True)
    p_set.add_argument("--avoid", action="append", default=[])
    p_set.add_argument("--domain", default="")
    p_set.add_argument("--evidence", default="")
    p_set.add_argument("--confidence", type=float, default=0.9)
    p_set.add_argument("--kind", choices=["meaning", "preference"], default="meaning")
    p_set.add_argument("--scope", choices=["project", "global"], default="global")
    p_set.set_defaults(func=cmd_set)

    p_list = sub.add_parser("list", help="List saved meanings/preferences.")
    p_list.add_argument("--scope", choices=["all", "project", "global"], default="all")
    p_list.add_argument("--kind", choices=["meaning", "preference"], default=None)
    p_list.add_argument("--json", action="store_true")
    p_list.set_defaults(func=cmd_list)

    p_profile = sub.add_parser("profile", help="Show confirmed working-style preferences.")
    p_profile.add_argument("--scope", choices=["all", "project", "global"], default="all")
    p_profile.add_argument("--json", action="store_true")
    p_profile.set_defaults(func=cmd_profile)

    p_compact = sub.add_parser("compact", help="Prune and rewrite memory, showing byte savings.")
    p_compact.set_defaults(func=cmd_compact)

    p_forget = sub.add_parser("forget", help="Delete saved meanings for a term.")
    p_forget.add_argument("term")
    p_forget.add_argument("--domain", default="")
    p_forget.add_argument("--scope", choices=["all", "project", "global"], default="all")
    p_forget.set_defaults(func=cmd_forget)

    p_stats = sub.add_parser("stats", help="Show memory size and limits.")
    p_stats.set_defaults(func=cmd_stats)

    p_path = sub.add_parser("path", help="Show where memory lives.")
    p_path.set_defaults(func=cmd_path)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
