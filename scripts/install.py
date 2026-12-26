#!/usr/bin/env python3
"""Install the understands skill into an AI agent host.

Supported hosts:
  opencode      ~/.config/opencode/skills + command/ + AGENTS.md
  claude        ~/.claude/skills + commands/ + CLAUDE.md
  antigravity   ~/.agents/skills (+ companion skills tellme, tools) + ~/.gemini/config/AGENTS.md
  commandcode   ~/.commandcode/skills + commands/ + AGENTS.md (+ companion skills)
  codex         ~/.agents/skills (+ companion skills tellme, tools) + ~/.codex/AGENTS.md
  cursor        ~/.cursor/skills + commands/ (+ companion skills) + AGENTS.md
  gemini        ~/.gemini/skills + commands/*.toml (+ companion skills) + ~/.gemini/GEMINI.md
  generic       .agents/skills + AGENTS.md (any AGENTS.md / Agent Skills host)

Run from a cloned repo:
    python scripts/install.py --host opencode
    python scripts/install.py --host auto
Add --scope project to install into the current repo instead of the user profile.

Everything is generated locally from the clone (no downloads). Re-running updates
in place; the pointer line in AGENTS.md/CLAUDE.md/GEMINI.md is added only once.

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
HOSTS = ("opencode", "claude", "antigravity", "commandcode", "codex", "cursor", "gemini", "generic")
IGNORE = shutil.ignore_patterns(
    ".git", "site", ".understands", "__pycache__", "*.pyc", ".agents",
    ".claude", ".opencode", ".cursor", ".commandcode", ".gemini", ".codex",
    ".env", ".venv", "node_modules",
)
COMMANDS = ("understands", "tellme", "tools")
ARGS_STYLE = {"opencode": "$", "claude": "$", "commandcode": "$", "cursor": "none", "gemini": "braces"}


def _detect_host() -> str:
    env = os.environ
    markers = [
        ("claude", ("CLAUDECODE", "CLAUDE_CODE", "CLAUDE_CODE_ENTRYPOINT")),
        ("antigravity", ("ANTIGRAVITY", "ANTIGRAVITY_IDE", "AGY_SESSION")),
        ("commandcode", ("COMMANDCODE", "COMMAND_CODE", "COMMANDCODE_SESSION")),
        ("codex", ("CODEX_SANDBOX", "CODEX_HOME", "CODEX_CLI")),
        ("cursor", ("CURSOR_TRACE_ID", "CURSOR_AGENT")),
        ("gemini", ("GEMINI_CLI", "GEMINI_CLI_SESSION")),
        ("opencode", ("OPENCODE", "OPENCODE_SESSION", "OPENCODE_SERVER")),
    ]
    for host, names in markers:
        if any(env.get(n) for n in names):
            return host
    home = Path.home()
    for host, folder in (("opencode", ".config/opencode"), ("claude", ".claude"), ("antigravity", ".gemini"), ("commandcode", ".commandcode"), ("codex", ".codex"), ("cursor", ".cursor"), ("gemini", ".gemini")):
        if (home / folder).exists():
            return host
    return "generic"


def _pointer_line(skill_dir: Path, host: str) -> str:
    skill_md = (skill_dir / "SKILL.md").as_posix()
    triage = (skill_dir / "scripts" / "triage.py").as_posix()
    toggle = (skill_dir / "scripts" / "toggle.py").as_posix()
    if host in ("opencode", "claude"):
        commands = "Commands: `/understands` toggles the skill, `/tellme` explains in plain words, `/tools` finds missing tools."
    elif host == "antigravity":
        commands = f"Skills: `/understands` activates the skill, `/tellme` explains, `/tools` finds missing tools; toggle with `python \"{toggle}\" toggle`."
    elif host == "commandcode":
        commands = f"Commands: `/understands` toggles, `/tellme` explains, `/tools` finds missing tools; if a name is shadowed by a built-in, use `/skill:tellme` or `/skill:tools`. Toggle script: `python \"{toggle}\" toggle`."
    elif host == "codex":
        commands = f"Skills: invoke `$understands`, `$tellme` or `$tools` (or pick from `/skills`); toggle with `python \"{toggle}\" toggle`."
    elif host == "cursor":
        commands = "Commands/skills: `/understands`, `/tellme`, `/tools` in agent chat; skills also appear under `/skills`."
    elif host == "gemini":
        commands = "Commands: `/understands`, `/tellme`, `/tools`; skills also appear under `/skills`. Toggle script: `python \"{toggle}\" toggle`."
    else:
        commands = f"Invoke the skill by name when relevant; toggle with `python \"{toggle}\" toggle`. `/tellme` and `/tools` workflows are in reference/tellme.md and reference/tools.md."
    return (
        f"- Before non-trivial tasks, load and apply the `understands` skill ({skill_md}). "
        f"Run its triage step first: `python \"{triage}\" \"<the user's request>\"`; "
        f"if it prints `understands: off`, skip the skill. {commands}"
    )


def _append_pointer(pointer_file: Path, skill_dir: Path, host: str) -> bool:
    """Append the pointer line once. Returns True if the file changed."""
    text = pointer_file.read_text(encoding="utf-8") if pointer_file.exists() else ""
    line = _pointer_line(skill_dir, host)
    if line in text:
        return False
    if "understands" in text and "triage.py" in text:
        return False
    block = line + "\n"
    if text and not text.endswith("\n"):
        text += "\n"
    if not text:
        block = "# Agent notes\n\n" + block
    pointer_file.parent.mkdir(parents=True, exist_ok=True)
    pointer_file.write_text(text + block, encoding="utf-8")
    return True


def _command_text(name: str, skill_dir: Path, host: str) -> Tuple[str, str]:
    """Return (description, body) for a custom slash command."""
    sdir = skill_dir.as_posix()
    style = ARGS_STYLE.get(host, "none")
    if name == "understands":
        desc = "Toggle the understands skill on or off"
        body = (
            "Run the understands toggle script with the shell tool and reply with ONLY its one-line output:\n\n"
            f'python "{sdir}/scripts/toggle.py" toggle\n\n'
            "If the user typed extra words after the command, ignore them."
        )
        return desc, body
    ref = f"{sdir}/reference/{name}.md"
    if style == "$":
        args_note = f"Topic / focus (may be empty): $ARGUMENTS"
    elif style == "braces":
        args_note = "Topic / focus (may be empty): {{args}}"
    else:
        args_note = "Topic / focus: whatever I typed after the command name in my message; if none, use the default below."
    if name == "tellme":
        desc = "Tell me about this project or a topic in simple words (from the project notebook + research)"
        body = (
            f"Use the understands skill's /tellme workflow at `{ref}`. Read that file and follow it.\n"
            f"{args_note}\n"
            "If no topic was given, tell the whole project in simple words (what it is, how it works, design + research reasoning, how to run it, verified/not verified, glossary) from `.understands/project.md` and the repo, in my language mix. No code dumps; say when something is not verifiable."
        )
        return desc, body
    desc = "Find missing tools/MCPs for this project and suggest free ones (asks before installing)"
    body = (
        f"Use the understands skill's /tools workflow at `{ref}`. Read that file and follow it.\n"
        f"{args_note}\n"
        f"Run `python \"{sdir}/scripts/doctor.py\" --json`, read `.understands/project.md` if present, pick the 1-2 most valuable gaps, research one free/trusted candidate each, explain output impact + caveat briefly, follow the install policy, and ask via the question tool before installing. Keep replies short; skip installs the user declines."
    )
    return desc, body


def _write_commands(skill_dir: Path, commands_dir: Path, host: str) -> List[Path]:
    out: List[Path] = []
    commands_dir.mkdir(parents=True, exist_ok=True)
    style = ARGS_STYLE.get(host, "none")
    for name in COMMANDS:
        desc, body = _command_text(name, skill_dir, host)
        if style == "braces":
            target = commands_dir / f"{name}.toml"
            content = f'description = "{desc}"\nprompt = \'\'\'\n{body}\n\'\'\'\n'
        elif style == "none":
            target = commands_dir / f"{name}.md"
            content = f"# {desc}\n\n{body}\n"
        else:
            target = commands_dir / f"{name}.md"
            content = f"---\ndescription: {desc}\n---\n{body}\n"
        target.write_text(content, encoding="utf-8")
        out.append(target)
    return out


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

    def t(user_path: Path, project_rel: str) -> Path:
        return user_path if scope == "user" else project / project_rel

    commands_dir: Optional[Path] = None
    commands_style: Optional[str] = None
    companions: List[str] = []

    if host == "opencode":
        skill_dir = t(home / ".config" / "opencode" / "skills" / "understands", ".opencode/skills/understands")
        commands_dir = t(home / ".config" / "opencode" / "command", ".opencode/command")
        commands_style = "md_front"
        pointer_file = t(home / ".config" / "opencode" / "AGENTS.md", "AGENTS.md")
    elif host == "claude":
        skill_dir = t(home / ".claude" / "skills" / "understands", ".claude/skills/understands")
        commands_dir = t(home / ".claude" / "commands", ".claude/commands")
        commands_style = "md_front"
        pointer_file = t(home / ".claude" / "CLAUDE.md", "CLAUDE.md")
    elif host == "antigravity":
        skill_dir = t(home / ".agents" / "skills" / "understands", ".agents/skills/understands")
        companions = ["tellme", "tools"]
        pointer_file = t(home / ".gemini" / "config" / "AGENTS.md", "AGENTS.md")
    elif host == "commandcode":
        skill_dir = t(home / ".commandcode" / "skills" / "understands", ".commandcode/skills/understands")
        commands_dir = t(home / ".commandcode" / "commands", ".commandcode/commands")
        commands_style = "md_front"
        companions = ["tellme", "tools"]
        pointer_file = t(home / ".commandcode" / "AGENTS.md", "AGENTS.md")
    elif host == "codex":
        skill_dir = t(home / ".agents" / "skills" / "understands", ".agents/skills/understands")
        companions = ["tellme", "tools"]
        pointer_file = t(home / ".codex" / "AGENTS.md", "AGENTS.md")
    elif host == "cursor":
        skill_dir = t(home / ".cursor" / "skills" / "understands", ".cursor/skills/understands")
        commands_dir = t(home / ".cursor" / "commands", ".cursor/commands")
        commands_style = "md_plain"
        companions = ["tellme", "tools"]
        pointer_file = t(home / ".cursor" / "AGENTS.md", "AGENTS.md")
    elif host == "gemini":
        skill_dir = t(home / ".gemini" / "skills" / "understands", ".gemini/skills/understands")
        commands_dir = t(home / ".gemini" / "commands", ".gemini/commands")
        commands_style = "toml"
        companions = ["tellme", "tools"]
        pointer_file = t(home / ".gemini" / "GEMINI.md", "GEMINI.md")
    else:  # generic
        skill_dir = t(home / ".agents" / "skills" / "understands", ".agents/skills/understands")
        companions = ["tellme", "tools"]
        pointer_file = t(home / ".gemini" / "AGENTS.md", "AGENTS.md")

    if skill_dir.exists():
        shutil.rmtree(skill_dir)
    skill_dir.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(repo, skill_dir, ignore=IGNORE)

    result: Dict[str, Any] = {
        "host": host,
        "scope": scope,
        "skill_dir": str(skill_dir),
        "skill_md": str(skill_dir / "SKILL.md"),
        "commands": [],
        "companions": [],
        "pointer": str(pointer_file),
    }

    if commands_dir is not None and commands_style is not None:
        result["commands"] = [str(p) for p in _write_commands(skill_dir, commands_dir, host)]
    if companions:
        result["companions"] = [str(p) for p in _install_companion_skills(skill_dir, skill_dir.parent, companions)]
    result["pointer_changed"] = _append_pointer(pointer_file, skill_dir, host)

    if host == "cursor" and scope == "project":
        rule_dir = project / ".cursor" / "rules"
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
                        help="user profile (default for named hosts except generic/cursor) or current project")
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
        names = ", ".join("/" + Path(p).stem for p in res["commands"])
        print(f"  commands: {len(res['commands'])} ({names}) -> {Path(res['commands'][0]).parent}")
    if res["companions"]:
        names = ", ".join("/" + Path(p).parent.name for p in res["companions"])
        print(f"  skills:   {names} (companion skills)")
    if res.get("cursor_rule"):
        print(f"  rule:     {res['cursor_rule']}")
    print(f"  pointer:  {res['pointer']} ({'updated' if res['pointer_changed'] else 'already present'})")
    print(f"Verify: {res['verify_cmd']}")
    print("Next: load SKILL.md from the skill path above and follow it. Run its scripts/triage.py first for non-trivial tasks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
