# Install

**Website:** https://understands.pages.dev/ · **Repo:** https://github.com/geethudinoyt/understands

Works with **OpenCode** (main target), **Claude Code**, **Google Antigravity**, **Command Code**, **OpenAI Codex**, **Cursor**, **Gemini CLI**, and any agent that reads `AGENTS.md` / `.agents/skills/`.

## Option A — paste one prompt into your agent (any host)

Copy this into OpenCode, Claude Code, Antigravity, Command Code, Codex, Cursor, Gemini CLI — or any agent that can run shell commands. It installs the skill and the slash commands for whatever host it is running in.

```text
Install the "understands" agent skill into this agent, then start using it.

Repo: https://github.com/geethudinoyt/understands

1. Clone the repo to a local tools folder:
   git clone https://github.com/geethudinoyt/understands.git ~/.understands-repo
   (Windows PowerShell: git clone https://github.com/geethudinoyt/understands.git "$env:USERPROFILE/.understands-repo")

2. Run the installer for the agent you are:
   - OpenCode (default): python ~/.understands-repo/scripts/install.py --host opencode
   - Claude Code:         python ~/.understands-repo/scripts/install.py --host claude
   - Antigravity:         python ~/.understands-repo/scripts/install.py --host antigravity
   - Command Code:        python ~/.understands-repo/scripts/install.py --host commandcode
   - Codex:               python ~/.understands-repo/scripts/install.py --host codex
   - Cursor:              python ~/.understands-repo/scripts/install.py --host cursor
   - Gemini CLI:          python ~/.understands-repo/scripts/install.py --host gemini
   - Other (AGENTS.md):   python ~/.understands-repo/scripts/install.py --host generic
   On Windows use "$env:USERPROFILE/.understands-repo/scripts/install.py".
   Add --scope project to install into the current repo instead of your user profile.

3. Run the verify command the installer prints:
   python "<installed-skill-dir>/scripts/verify.py"
   It must end with "ALL AUTOMATED CHECKS PASSED".

4. Load the installed SKILL.md from the path the installer printed and follow it from now on.
   For every non-trivial task run python "<installed-skill-dir>/scripts/triage.py" "<my request>" first;
   if it prints "understands: off", skip the skill.

5. Reply in 3 short lines: the installed path, the commands available where your host supports them
   (/understands to toggle, /tellme to explain in plain words, /tools to find missing tools),
   and the verify result.
```

The installer is idempotent — re-run it to update. It copies the skill from your local clone, writes host-correct command files / companion skills with the right paths, and appends one pointer line to `AGENTS.md` / `CLAUDE.md` / `GEMINI.md` (added only once).

## Commands per host

| Host | `/understands` | `/tellme` | `/tools` | Installed as |
|---|---|---|---|---|
| **OpenCode** (main) | toggles on/off | ✓ | ✓ | `~/.config/opencode/command/*.md` |
| **Claude Code** | toggles on/off | ✓ | ✓ | `~/.claude/commands/*.md` |
| **Antigravity** | activates the skill (toggle with `scripts/toggle.py toggle`) | ✓ companion skill | ✓ companion skill | `~/.agents/skills/understands` + `tellme`, `tools` |
| **Command Code** | toggles on/off | ✓ | ✓ (`/skill:tools` if a built-in shadows it) | `~/.commandcode/commands/*.md` + skills incl. companions |
| **Cursor** | toggles on/off | ✓ | ✓ | `.cursor/commands/*.md` (or `~/.cursor/commands`) + skills |
| **Gemini CLI** | toggles on/off | ✓ | ✓ | `~/.gemini/commands/*.toml` + skills |
| **Codex** | `$understands` (or `/skills`) | `$tellme` | `$tools` | `~/.agents/skills/understands`, `tellme`, `tools` |
| **Generic** (Copilot, Windsurf, Cline…) | skill via `AGENTS.md`; toggle with `toggle.py toggle` | skill workflow | skill workflow | `.agents/skills/` + `AGENTS.md` |

## What `scripts/install.py` does per host

| Host | `--host` | User scope (default) | Project scope (`--scope project`) |
|---|---|---|---|
| **OpenCode** | `opencode` | `~/.config/opencode/skills/understands` + `~/.config/opencode/command/` + pointer `~/.config/opencode/AGENTS.md` | `.opencode/skills/understands` + `.opencode/command/` + `AGENTS.md` |
| **Claude Code** | `claude` | `~/.claude/skills/understands` + `~/.claude/commands/` + `~/.claude/CLAUDE.md` | `.claude/skills/understands` + `.claude/commands/` + `CLAUDE.md` |
| **Antigravity** | `antigravity` | `~/.agents/skills/understands` + companion skills `tellme`, `tools` + `~/.gemini/config/AGENTS.md` | `.agents/skills/understands` + companions + `AGENTS.md` |
| **Command Code** | `commandcode` | `~/.commandcode/skills/understands` + `~/.commandcode/commands/` + companions + `~/.commandcode/AGENTS.md` | `.commandcode/skills/understands` + `.commandcode/commands/` + `AGENTS.md` |
| **Codex** | `codex` | `~/.agents/skills/understands`, `tellme`, `tools` + `~/.codex/AGENTS.md` | `.agents/skills/...` + `AGENTS.md` |
| **Cursor** | `cursor` (project default) | `~/.cursor/skills/understands` + companions + `~/.cursor/commands/` + `~/.cursor/AGENTS.md` | `.cursor/skills/understands` + companions + `.cursor/commands/` + `.cursor/rules/understands.mdc` + `AGENTS.md` |
| **Gemini CLI** | `gemini` | `~/.gemini/skills/understands` + companions + `~/.gemini/commands/*.toml` + `~/.gemini/GEMINI.md` | `.gemini/...` + `GEMINI.md` |
| **Generic** | `generic` (project default) | `~/.agents/skills/understands` + companions + `~/.gemini/AGENTS.md` | `.agents/skills/understands` + companions + `AGENTS.md` |

`--host auto` guesses from environment markers (`CLAUDECODE`, `ANTIGRAVITY`, `COMMANDCODE`, `CODEX_*`, `CURSOR_TRACE_ID`, `GEMINI_CLI`, `OPENCODE*`) and existing config folders — pass `--host` explicitly to be sure.

### Host notes

- **OpenCode / Claude Code:** commands are front-matter markdown with `$ARGUMENTS`; they call the installed scripts by absolute path.
- **Command Code:** custom commands live in `~/.commandcode/commands/` (or `.commandcode/commands/`), named `/understands`, `/tellme`, `/tools` with `$ARGUMENTS`; skills live in `.commandcode/skills/` (priority over `.agents/skills/`). If any host version shadows a custom command with a built-in, the companion skills still work as `/skill:tellme` and `/skill:tools`.
- **Antigravity:** skills follow the open `SKILL.md` standard and are invoked as `/<skill-name>` — `/understands` runs the skill, `/tellme` and `/tools` are companion skills. Toggle state is `python scripts/toggle.py toggle`.
- **Cursor:** plain-Markdown commands in `.cursor/commands/` (or `~/.cursor/commands/`) plus skills; a project rule `.cursor/rules/understands.mdc` is added too.
- **Codex:** custom prompts are deprecated in current Codex; everything is installed as skills in `.agents/skills` (`~/.agents/skills`) — invoke `$understands`, `$tellme`, `$tools`, or pick from `/skills`. The pointer is in `~/.codex/AGENTS.md`.
- **Gemini CLI:** custom commands are TOML files in `~/.gemini/commands/` (or `.gemini/commands/`) using `{{args}}`; skills live in `~/.gemini/skills/` (or `.gemini/skills/`). After install run `/commands reload` if needed.

## Option B — manual (OpenCode, main target)

PowerShell (Windows):

```powershell
$skill = "$env:USERPROFILE\.config\opencode\skills\understands"
$cmd = "$env:USERPROFILE\.config\opencode\command"
git clone https://github.com/geethudinoyt/understands.git $skill
New-Item -ItemType Directory -Force $cmd | Out-Null
Copy-Item "$skill\commands\opencode\*.md" $cmd
python "$skill\scripts\verify.py"
```

macOS / Linux:

```bash
git clone https://github.com/geethudinoyt/understands.git ~/.config/opencode/skills/understands
mkdir -p ~/.config/opencode/command
cp ~/.config/opencode/skills/understands/commands/opencode/*.md ~/.config/opencode/command/
python ~/.config/opencode/skills/understands/scripts/verify.py
```

Then add one line to `~/.config/opencode/AGENTS.md` (or the project's `AGENTS.md`):

```
Before non-trivial tasks, load and apply the `understands` skill (`~/.config/opencode/skills/understands/SKILL.md`). Run its triage step first (`python scripts/triage.py "<request>"`); if it prints `understands: off`, skip the skill.
```

## Uninstall

- Delete the skill folder (path printed by the installer).
- Delete the generated command files (`understands`, `tellme`, `tools` — `.md` / `.toml`) and companion skill folders (`tellme/`, `tools/`).
- Remove the `understands` pointer line from the host `AGENTS.md` / `CLAUDE.md` / `GEMINI.md` and, for Cursor projects, `.cursor/rules/understands.mdc`.
- Optional: delete `~/.understands/` (toggle state, local memory/preferences); project notebooks are `.understands/project.md` in repos.

## Troubleshooting

- **Slash command not visible?** Open a new session after install (OpenCode, Claude Code, Codex). Gemini CLI: run `/commands reload`. Antigravity: reload window or start a new conversation; skills are under `/` or `Plugins → Installed`.
- **Commands not showing in Codex?** Current Codex uses skills: type `/skills` or `$understands` (or `$tellme`, `$tools`).
- **Command shadowed in Command Code?** Built-ins win over custom commands by design; use `/skill:tellme` or `/skill:tools` (the companion skills) — or `/skill:understands`.
- **Windows encoding errors?** Run `python scripts/verify.py` (ASCII-safe output) instead of `audit.py` directly.
- **Host not listed?** Use `--host generic` or `--host generic --scope project`; it installs `.agents/skills/understands` + `AGENTS.md` pointer any AGENTS.md-reading agent can follow.
