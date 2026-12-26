# Install

**Website:** https://understands.pages.dev/ · **Repo:** https://github.com/geethudinoyt/understands

## Option A — paste one prompt into your agent (any host)

Copy this into OpenCode, Claude Code, Antigravity, Codex, Cursor — or any agent that can run shell commands. It installs the skill for whatever host it is running in.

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
   - Codex:               python ~/.understands-repo/scripts/install.py --host codex
   - Cursor:              python ~/.understands-repo/scripts/install.py --host cursor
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

The installer is idempotent — re-run it to update. It copies the skill from your local clone, installs commands / companion skills where the host supports them, and appends one pointer line to `AGENTS.md` / `CLAUDE.md` (added only once).

## What `scripts/install.py` does per host

| Host | `--host` | User scope (default) | Project scope (`--scope project`) | Commands / extras |
|---|---|---|---|---|
| **OpenCode** (main) | `opencode` | `~/.config/opencode/skills/understands` + `~/.config/opencode/command/*.md` + pointer in `~/.config/opencode/AGENTS.md` | `.opencode/skills/understands` + `.opencode/command/` + `AGENTS.md` | `/understands`, `/tellme`, `/tools` |
| **Claude Code** | `claude` | `~/.claude/skills/understands` + `~/.claude/commands/*.md` + pointer in `~/.claude/CLAUDE.md` | `.claude/skills/understands` + `.claude/commands/` + `CLAUDE.md` | `/understands`, `/tellme`, `/tools` |
| **Google Antigravity** | `antigravity` | `~/.agents/skills/understands` + companion skills `tellme`, `tools` + rule line in `~/.gemini/config/AGENTS.md` | `.agents/skills/understands` (+ companions) + `AGENTS.md` | `/understands` invokes the skill; `/tellme`, `/tools` as companion skills |
| **OpenAI Codex** | `codex` | `~/.agents/skills/understands` + pointer in `~/.codex/AGENTS.md` | `.agents/skills/understands` + `AGENTS.md` | skill auto-discovered from `.agents/skills` |
| **Cursor** | `cursor` | `~/.agents/skills/understands` + pointer in `~/.cursor/AGENTS.md` | `.cursor/skills/understands` + `.cursor/rules/understands.mdc` + `AGENTS.md` | skills auto-loaded; rule file added for project scope |
| **Anything else** (Copilot, Windsurf, Cline, Gemini CLI… that read `AGENTS.md` / `.agents/skills`) | `generic` (defaults to project scope) | `~/.agents/skills/understands` + pointer in `~/.gemini/AGENTS.md` | `.agents/skills/understands` + `AGENTS.md` | the agent reads the pointer and loads `SKILL.md` |

`--host auto` guesses from environment markers (`CLAUDECODE`, `ANTIGRAVITY`, `CODEX_*`, `CURSOR_TRACE_ID`, `OPENCODE*`) and existing config folders — pass `--host` explicitly to be sure.

Antigravity notes: skills follow the open `SKILL.md` standard (`~/.agents/skills/` or `<workspace>/.agents/skills/`); invoking `/understands` runs the skill itself. Toggle state is still `python scripts/toggle.py toggle` (or say "turn understands off"). Companion skills `tellme` and `tools` are tiny wrappers pointing at the main skill's `reference/tellme.md` and `reference/tools.md`.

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
- Delete the copied command / companion skill files (`understands.md`, `tellme.md`, `tools.md` or `tellme/`, `tools/` skill folders).
- Remove the `understands` pointer line from the host `AGENTS.md` / `CLAUDE.md`.
- Optional: delete `~/.understands/` (toggle state, doctor state, local memory/preferences; project notebooks are `.understands/project.md` in repos).

## Troubleshooting

- **Slash command not visible?** Open a new session after install (commands load at session start).
- **Windows encoding errors?** Run `python scripts/verify.py` (ASCII-safe output) instead of `audit.py` directly.
- **Host not listed?** Use `--host generic` or `--host generic --scope project`; it installs to `.agents/skills/understands` and adds an `AGENTS.md` pointer any AGENTS.md-reading agent can follow.
