#!/usr/bin/env python3
"""Install the understands skill into an AI agent host (OpenCode, Claude Code,
Antigravity, Codex, Cursor, or any AGENTS.md / .agents/skills agent).

Run from a cloned repo:
    python scripts/install.py --host opencode
    python scripts/install.py --host claude
    python scripts/install.py --host antigravity
    python scripts/install.py --host codex
    python scripts/install.py --host cursor
    python scripts/install.py --host generic
    python scripts/install.py --host auto
Add --scope project (default: user profile) to install into the current repo.
Use --project PATH to target a different project folder with --scope project.

It copies the skill, installs slash commands / companion skills where the host
supports them, and appends one pointer line to the host's AGENTS.md / CLAUDE.md
(idempotent). Nothing is downloaded; it works from the local clone.

Python 3.8+, standard library only.
"""
from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

REPO = Path(__file__).resolve().parent.parent
HOSTS = ("opencode", "claude", "antigravity", "codex", "cursor", "generic")
IGNORE = shutil.ignore_patterns(
    ".git", "site", ".understands", "__pycache__", "*.pyc", ".agents",
    ".claude", ".opencode", ".cursor", ".env", ".venv", "node_modules",
)

POINTER_MARKER = "understands-skill"


def _pointer_line(skill_dir: Path, host: str = "opencode") -> str:
    skill_md = (skill_dir / "SKILL.md").as_posix()
    triage = (skill_dir / "scripts" / "triage.py").as_posix()
    toggle = (skill_dir / "scripts" / "toggle.py").as_posix()
    if host in ("opencode", "claude"):
        commands = "Commands: `/understands` toggles the skill, `/tellme` explains in plain words, `/tools` finds missing tools."
    elif host == "antigravity":
        commands = f"Skills: `/understands` activates the skill, `/tellme` explains, `/tools` finds missing tools; toggle with `python \"{toggle}\" toggle`."
    else:
        commands = f"Invoke the skill by name when relevant; toggle with `python \"{toggle}\" toggle`. `/tellme` and `/tools` workflows are in reference/tellme.md and reference/tools.md."
    return (
        f"- Before non-trivial tasks, load and apply the `understands` skill ({skill_md}). "
        f"Run its triage step first: `python \"{triage}\" \"<the user's request>\"`; "
        f"if it prints `understands: off`, skip the skill. {commands}"
    )


def _append_pointer(pointer_file: Path, skill_dir: Path, host: str = "opencode") -> bool:
    """Append the pointer line once. Returns True if the file changed."""
    text = pointer_file.read_text(encoding="utf-8") if pointer_file.exists() else ""
    line = _pointer_line(skill_dir, host)
    if line in text:
        return False
    # older manual installs may already mention the skill + triage script in another wording
    if "understands" in text and "triage.py" in text:
        return False
    block = f"{line}\n"
    if text and not text.endswith("\n"):
        text += "\n"
    if not text:
        block = "# Agent notes\n\n" + block
    pointer_file.parent.mkdir(parents=True, exist_ok=True)
    pointer_file.write_text(text + block, encoding="utf-8")
    return True


def _companion_skill(main_dir: Path, name: str) -> str:
    ref = (main_dir / "reference" / f"{name}.md").as_posix()
    if name == "tellme":
        desc = "Tell me about the current project or a named topic in simple words using the understands project notebook and research ledger. Use when the user says /tellme or asks for a plain-language explanation of this project."
        body = (
            "Read and follow the workflow in `" + ref + "`.\n\n"
            "Topic: whatever the user wrote after /tellme. If nothing was given, tell the whole project simply "
            "(what it is, how it works, design + research reasoning, how to run it, verified/not verified, glossary) "
            "from `.understands/project.md` and the repo, in the user's language mix.\n"
        )
    else:
        desc = "Find missing tools or MCPs for this project and suggest free ones (asks before installing). Use when the user says /tools or asks what is missing for this project."
        body = (
            "Read and follow the workflow in `" + ref + "`.\n\n"
            "Run scripts/doctor.py, read `.understands/project.md` if present, pick the top 1-2 gaps, research one free/trusted candidate each, "
            "explain the output impact briefly, follow the install policy, and ask before installing. Focus: whatever the user wrote after /tools.\n"
        )
    return f"---\nname: {name}\ndescription: {desc}\n---\n\n# {name}\n\n{body}"


def _install_companion_skills(skill_dir: Path, skills_root: Path, names: List[str]) -> List[Path]:
    out: List[Path] = []
    for name in names:
        dest = skills_root / name
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "SKILL.md").write_text(_companion_skill(skill_dir, name), encoding="utf-8")
        out.append(dest / "SKILL.md")
    return out


def _copy_commands(src_sub: str, dst_dir: Path) -> List[Path]:
    out: List[Path] = []
    src = REPO / src_sub
    if not src.exists():
        return out
    dst_dir.mkdir(parents=True, exist_ok=True)
    for path in sorted(src.glob("*.md")):
        target = dst_dir / path.name
        shutil.copy2(path, target)
        out.append(target)
    return out


def _detect_host() -> str:
    env = os.environ
    markers = [
        ("claude", ("CLAUDECODE", "CLAUDE_CODE", "CLAUDE_CODE_ENTRYPOINT")),
        ("antigravity", ("ANTIGRAVITY", "ANTIGRAVITY_IDE", "AGY_SESSION")),
        ("codex", ("CODEX_SANDBOX", "CODEX_HOME", "CODEX_CLI")),
        ("cursor", ("CURSOR_TRACE_ID", "CURSOR_AGENT")),
        ("opencode", ("OPENCODE", "OPENCODE_SESSION", "OPENCODE_SERVER")),
    ]
    for host, names in markers:
        if any(env.get(n) for n in names):
            return host
    if (Path.home() / ".config" / "opencode").exists():
        return "opencode"
    if (Path.home() / ".claude").exists():
        return "claude"
    return "generic"


def install(
    host: str,
    scope: str = "user",
    project: Optional[Path] = None,
    repo: Path = REPO,
) -> Dict[str, Any]:
    home = Path.home()
    project = Path(project) if project else Path.cwd()
    if scope == "project":
        project.mkdir(parents=True, exist_ok=True)

    result: Dict[str, Any] = {"host": host, "scope": scope, "commands": [], "companions": [], "pointer": None, "pointer_changed": False}

    def target(user_path: Path, project_rel: str) -> Path:
        if scope == "user":
            return user_path
        return project / project_rel

    # Resolve per-host layout
    commands_src: Optional[str] = None
    if host == "opencode":
        skill_dir = target(home / ".config" / "opencode" / "skills" / "understands", ".opencode/skills/understands")
        commands_dir = target(home / ".config" / "opencode" / "command", ".opencode/command")
        pointer_file = target(home / ".config" / "opencode" / "AGENTS.md", "AGENTS.md")
        commands_src = "commands/opencode"
    elif host == "claude":
        skill_dir = target(home / ".claude" / "skills" / "understands", ".claude/skills/understands")
        commands_dir = target(home / ".claude" / "commands", ".claude/commands")
        pointer_file = target(home / ".claude" / "CLAUDE.md", "CLAUDE.md")
        commands_src = "commands/claude-code"
    elif host == "antigravity":
        skill_dir = target(home / ".agents" / "skills" / "understands", ".agents/skills/understands")
        commands_dir = None
        pointer_file = target(home / ".gemini" / "config" / "AGENTS.md", "AGENTS.md")
    elif host == "codex":
        skill_dir = target(home / ".agents" / "skills" / "understands", ".agents/skills/understands")
        commands_dir = None
        pointer_file = target(home / ".codex" / "AGENTS.md", "AGENTS.md")
    elif host == "cursor":
        # Cursor: project skills preferred (auto-loaded from .cursor/skills or .agents/skills)
        skill_dir = target(home / ".agents" / "skills" / "understands", ".cursor/skills/understands")
        commands_dir = None
        pointer_file = target(home / ".cursor" / "AGENTS.md", "AGENTS.md")
    else:  # generic
        skill_dir = target(home / ".agents" / "skills" / "understands", ".agents/skills/understands")
        commands_dir = None
        pointer_file = target(home / ".gemini" / "AGENTS.md", "AGENTS.md")

    # 1) copy the skill
    if skill_dir.exists():
        shutil.rmtree(skill_dir)
    skill_dir.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(repo, skill_dir, ignore=IGNORE)
    result["skill_dir"] = str(skill_dir)
    result["skill_md"] = str(skill_dir / "SKILL.md")

    # 2) commands
    if commands_src and commands_dir is not None:
        result["commands"] = [str(p) for p in _copy_commands(commands_src, commands_dir)]

    # 3) Antigravity companion skills so /tellme and /tools work as slash-invoked skills
    if host == "antigravity":
        skills_root = skill_dir.parent
        result["companions"] = [str(p) for p in _install_companion_skills(skill_dir, skills_root, ["tellme", "tools"])]

    # 4) pointer line in AGENTS.md / CLAUDE.md
    result["pointer"] = str(pointer_file)
    result["pointer_changed"] = _append_pointer(pointer_file, skill_dir, host)

    # 5) cursor project rule (optional, for older Cursor rules discovery)
    if host == "cursor" and scope == "project":
        rule_dir = project / ".cursor" / "rules"
        if rule_dir.parent.exists() or True:
            rule_dir.mkdir(parents=True, exist_ok=True)
            rule = rule_dir / "understands.mdc"
            rule.write_text(
                "---\ndescription: understands skill - decode vague prompts, research before UI work, ask when it matters\nalwaysApply: false\n---\n\n"
                + _pointer_line(skill_dir, host) + "\n",
                encoding="utf-8",
            )
            result["cursor_rule"] = str(rule)

    result["verify_cmd"] = f'python "{skill_dir / "scripts" / "verify.py"}"'
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Install the understands skill into an AI agent host.")
    parser.add_argument("--host", choices=["auto"] + list(HOSTS), default="auto")
    parser.add_argument("--scope", choices=["user", "project"], default=None,
                        help="user profile (default for named hosts) or current project")
    parser.add_argument("--project", default=None, help="Project folder for --scope project (default: cwd)")
    args = parser.parse_args()

    host = _detect_host() if args.host == "auto" else args.host
    scope = args.scope
    if scope is None:
        scope = "project" if host in ("generic", "cursor") else "user"

    try:
        res = install(host=host, scope=scope, project=Path(args.project) if args.project else None)
    except OSError as exc:
        print(f"Install failed: {exc}", file=sys.stderr)
        return 1

    print(f"Installed understands skill - host={res['host']}, scope={res['scope']}")
    print(f"  skill:    {res['skill_md']}")
    if res["commands"]:
        print(f"  commands: {len(res['commands'])} installed ({', '.join(Path(p).name for p in res['commands'])})")
    if res["companions"]:
        print(f"  skills:   {', '.join('/' + Path(p).parent.name for p in res['companions'])} (Antigravity slash-invoked)")
    if res.get("cursor_rule"):
        print(f"  rule:     {res['cursor_rule']}")
    print(f"  pointer:  {res['pointer']} ({'updated' if res['pointer_changed'] else 'already present'})")
    print(f"Verify: {res['verify_cmd']}")
    print("Next: load SKILL.md from the skill path above and follow it. Run its scripts/triage.py first for non-trivial tasks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
