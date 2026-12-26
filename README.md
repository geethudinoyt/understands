# Understands

**Website: [understands.pages.dev](https://understands.pages.dev/)** · **Install by prompt:** see [INSTALL.md](INSTALL.md) (OpenCode · Claude Code · Antigravity · Command Code · Codex · Cursor · Gemini CLI · any AGENTS.md agent)

A portable **agent skill** that turns messy, human prompts into precise intent — then builds the right thing, shows its work, and learns the user's vocabulary.

> "Make it colorful." "Don't make it AI slop." "Make it like a comic book." "Improve SEO."
> Every one of those means something specific. This skill decodes them.

## A note from the two of us

This started as a long conversation between a student who thinks in systems and his AI buddy who kept asking, *"wait — what do you actually mean?"* We built it together. It is called **understands** because that is the job: to listen past your words to what you meant, ask the one question worth asking, show you instead of guessing, and remember what matters to you - not what you typed.

It is for every builder who knows what they mean but not yet the words.

## What it does

0. **Triages first** — a tiny deterministic script prints only the plan this request needs: ask? two demos? research? learn? which reference file to load? any saved memory hits? budgets. Trivial tasks skip everything.
1. **Restates** your intent in one or two lines before touching anything.
2. **Checks meaning-memory** — what *you* mean by "colorful" (multi-accent palette, not rainbow flashing).
3. **Asks only when it matters** — structured multiple-choice questions, batched, never buried in prose; zero questions when the plan says so.
4. **Shows instead of asking** — for visual ambiguity it researches references, invents genuinely different directions and shows 2–3 designed demos (blank scaffold, no preset themes); consequence lists for architecture forks — only when flagged.
5. **Researches the present** — only when flagged, timeboxed to two searches, official sources first; no stale checklist.
6. **States its assumptions** — the translated brief + what it decoded.
7. **Verifies** against the brief, not just "it compiles".
8. **Learns** from your corrections — stored locally, only with evidence, never from guesses.
9. **Designs UI on purpose** — even when you never mention design: category research on real products, AI-slop audit, vision/screenshot loop when available, 5-line direction card (`ui-craft.md`).
10. **Finds missing tools with consent** — can't open a reel/PDF/site or need motion graphics? researches one tool/skill/MCP, asks before installing, re-plans (`capability-research.md`).
11. **Has an on/off switch** — `/understands` toggles the skill; when off, triage prints `understands: off` and the skill is skipped.
12. **Continues across sessions** — a tiny project notebook (`.understands/project.md`) keeps goal, chosen direction, tokens, decisions, research ledger and open questions; the agent reads it first and keeps it current.
13. **Finishes like a reviewer and learns like a teammate** — red-team pass against the brief, 3–5 research notes in the report, one-question mini retro after delivery, memory only from explicit answers.
14. **Explains things simply** — `/tellme` explains the whole project (or a topic you name) in plain language from the notebook + research ledger.

## Files

| File | Purpose |
|---|---|
| `SKILL.md` | The skill itself — the loop, question rules, anti-patterns |
| `reference/playbook.md` | How to work on any request: react → decode → think/research → small step → verify |
| `reference/ui-craft.md` | Proactive UI pass (compact): product form, product/feature research, interaction map, references, directions, demos, subagent roles, vision loop, QA |
| `reference/visual-craft.md` | On-demand craft depth: colour/contrast, typography, layout, original SVG, keyframes/motion, finish |
| `reference/capability-research.md` | Missing tool/skill/MCP: doctor → research → explain the difference → consent/policy → install → verify → re-plan |
| `reference/fuzzy-terms.md` | Vague word → concrete requirement table |
| `reference/questioning.md` | When/how to ask, A/B demos, architecture forks |
| `reference/research.md` | How to research & search the web: question-first, query craft, source hierarchy, freshness |
| `reference/memory.md` | Meaning/preference memory: shape, caps, hygiene |
| `templates/brief.md` | Translated brief template |
| `examples/` | Worked examples (purple slop, comic book) |
| `scripts/triage.py` | Deterministic router: flags (`ask/demo/research/learn/ui_plan/capability`), refs, memory hits, notebook hint, budgets |
| `scripts/notebook.py` + `templates/project.md` | Tiny project notebook (`.understands/project.md`): init/show/compact/path |
| `scripts/doctor.py` | Read-only local report: executables, Python modules, MCP configs (counts only), notebook |
| `scripts/mcp_config.py` | Reversible MCP config helper: list / add local or remote / remove, with backup; never prints secrets |
| `scripts/toggle.py` | On/off (`/understands`), install policy (`ask`/`auto-low-risk`), budget mode (`standard`/`quick`) |
| `commands/` | Short slash-command templates for OpenCode + Claude Code: `/understands`, `/tellme`, `/tools` (details in `reference/tellme.md`, `reference/tools.md`) |
| `ci/tests.yml` | GitHub Actions workflow template (copy to `.github/workflows/`; see CI note) |
| `scripts/demo.py` + `templates/demo.html`, `templates/demo-app.html` | Blank demo scaffold: `demo-a.html` + `demo-b.html` (up to `--count 8`), same copy, **no baked theme**; `--kind app` = app-shell wireframe for tools, `--kind page` = content page |
| `scripts/eval_triage.py` + `evals/cases.json` | Deterministic eval cases (18) and runner |
| `scripts/audit.py` | Verification: instruction-load budgets per profile, reference integrity, command brevity, frontmatter |
| `scripts/verify.py` | One-command release verify: unit tests + triage evals + audit |
| `evals/smoke.md` | Manual behavioural smoke tests + 7-check scorecard for fresh sessions |
| `site/` | Source of the website at [understands.pages.dev](https://understands.pages.dev/) (Cloudflare Pages, static, no build step) |
| `scripts/install.py` + `INSTALL.md` | Host-aware installer (OpenCode, Claude Code, Antigravity, Codex, Cursor, generic) + copyable install prompt |
| `tests/test_install.py` | Installer tests for every host path + idempotent pointer |
| `tests/` | Unittest suite (memory, triage, demo, evals, toggle, notebook, doctor, mcp_config) |
| `scripts/memory.py` | Tiny meaning-memory CLI — Python 3 stdlib only |
| `tests/` | Unittest suite: memory, triage, demo scaffold, eval cases (19 tests) |
| `evals/README.md` | Behavioural eval protocol + rubric per case |

```bash
# try the router yourself
python scripts/triage.py "It's purple everywhere. Don't make it look AI slop, use more colors."
python scripts/triage.py "Should we use Postgres or SQLite for the backend? What architecture would scale?"
python scripts/triage.py "Rename count to total in src/utils.py"   # trivial: yes
```

Minimum version: `SKILL.md` + one reference + `scripts/memory.py`.

## Install

Requires Python 3.8+ for the memory script (optional — the agent can also read/write the JSON directly).

### Claude Code

```bash
# personal (all projects)
git clone https://github.com/geethudinoyt/understands.git ~/.claude/skills/understands

# or project-scoped
git clone https://github.com/geethudinoyt/understands.git .claude/skills/understands
```

### OpenCode

```bash
# personal
git clone https://github.com/geethudinoyt/understands.git ~/.config/opencode/skills/understands
# Windows: %USERPROFILE%\.config\opencode\skills\understands

# or project-scoped
git clone https://github.com/geethudinoyt/understands.git .opencode/skills/understands

# optional slash commands (/understands toggles; /tellme explains) — Windows PowerShell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.config\opencode\command" | Out-Null
Copy-Item "$env:USERPROFILE\.config\opencode\skills\understands\commands\opencode\understands.md" "$env:USERPROFILE\.config\opencode\command\understands.md"
Copy-Item "$env:USERPROFILE\.config\opencode\skills\understands\commands\opencode\tellme.md" "$env:USERPROFILE\.config\opencode\command\tellme.md"
Copy-Item "$env:USERPROFILE\.config\opencode\skills\understands\commands\opencode\tools.md" "$env:USERPROFILE\.config\opencode\command\tools.md"
```

Claude Code slash commands:

```bash
mkdir -p ~/.claude/commands
cp ~/.claude/skills/understands/commands/claude-code/understands.md ~/.claude/commands/understands.md
cp ~/.claude/skills/understands/commands/claude-code/tellme.md ~/.claude/commands/tellme.md
cp ~/.claude/skills/understands/commands/claude-code/tools.md ~/.claude/commands/tools.md
```

### Toggle on/off

- **OpenCode:** type `/understands` — it flips the skill on/off and prints `understands: on` or `understands: off`.
- **Anywhere:** `python scripts/toggle.py toggle` (or `on` / `off` / `status`).
- State: `~/.understands/state.json` — `{"enabled":false}`. When off, triage prints `understands: off - skill disabled by user` and the agent skips it.
- One-session override: set env `UNDERSTANDS_ENABLED=off`.

### Tools, install policy, budget mode

- **`/tools`** — the agent runs `scripts/doctor.py`, reads the project notebook, spots the 1–2 missing capabilities that would most improve *this* project, researches a free/trusted candidate for each, explains what changes for your output, and asks before installing.
- **Doctor (read-only):** `python scripts/doctor.py` (or `--json`, `--missing`) — what executables, Python modules and MCP configs already exist locally; never prints secrets.
- **Install policy:** `python scripts/toggle.py policy` → `install-policy: ask` (default) or `auto-low-risk`. `auto-low-risk` lets the agent install **without asking only** when a tool is free + open-source + local + needs no account/API key + standard install + easily reversible; everything else still asks.
- **Budget mode:** `python scripts/toggle.py mode` → `budget-mode: standard` (research 2 / UI 4 / capability 3 searches) or `quick` (1 / 2 / 1).
- **MCP config helper (OpenCode):** `python scripts/mcp_config.py list`, `... add <name> --command "npx -y <pkg>"` or `--url <url>`, `... remove <name>` — backs up the config first, refuses duplicates without `--replace`, never prints secrets.

### Verify a release

```bash
python scripts/verify.py        # unit tests + triage evals + audit, one summary
python scripts/audit.py         # instruction budgets per profile, refs exist, short commands
python scripts/eval_triage.py   # 18 deterministic routing cases
```

Then run the manual smoke tests in `evals/smoke.md` in a fresh session (UI build, `/tools`, `/tellme`, reel capability, correction→memory, trivial edit) and score 7 checks. Automated checks cannot prove a model obeys the skill.

### CI

`ci/tests.yml` is the GitHub Actions workflow template (runs tests + evals). Copy it to `.github/workflows/tests.yml` to activate. (Pushing workflow files needs a token with `workflow` scope: `gh auth refresh -h github.com -s workflow`.)

### Other agents

Any agent that supports `SKILL.md` (Codex, Cursor, Gemini CLI, etc.) — copy the folder into its skills directory. If your agent has no skills support, put the folder at `skills/understands/` in your repo and add this line to `AGENTS.md` / `.cursorrules` / your system prompt:

```
Before every task, read and apply skills/understands/SKILL.md.
```

### Make it always-on

Skills are model-invoked. To raise the odds it loads every session, add the line above to `AGENTS.md` / `CLAUDE.md`, or inject it via a plugin/hook system-prompt transform if your agent supports one.

## Meaning-memory

Memory is **only what the agent learned about what you mean** — not prompts, not chats, not summaries. It is a dictionary of confirmed meanings.

- global: `~/.understands/preferences.json` (travels across projects)
- project: `.understands/preferences.json` in the repo root (overrides global for the same term + domain)

```bash
python scripts/memory.py resolve "colorful" --domain web
# → means: multi-accent palette... / avoid: rainbow flashing

python scripts/memory.py set "colorful" \
  --means "multi-accent palette: primary + secondary + 1-2 accents" \
  --avoid "rainbow flashing" \
  --domain web --evidence "user: not that purple slop, use more colors"

# confirmed working-style preference (not a guess)
python scripts/memory.py set "two-demos-first" --kind preference \
  --means "show two demo variants before building" --evidence "user: show me two options first"

python scripts/memory.py profile     # working-style preferences only
python scripts/memory.py list        # meanings + preferences
python scripts/memory.py compact     # prune + rewrite, show byte savings
python scripts/memory.py forget "colorful" --domain web
python scripts/memory.py stats
```

**Tiny by design** (file size and context size):

- Compact one-line JSON; a typical memory is **1–3 KB**.
- Hard caps: **200 entries**, 3 meanings, 3 avoid-notes, 140 chars each, 120 chars evidence — auto-clipped, de-duplicated, and low-confidence/old entries auto-pruned.
- `resolve` prints at most 5 matches; empty fields are omitted.
- `set` is only called after an explicit user correction or confirmation. A guess is not a preference.

```bash
# run the tests
python -m unittest discover -s tests -v
```

## Update policy

This skill is meant to be **alive**:

- The decoding tables grow via community PRs — one fuzzy word at a time.
- Fast-moving facts are **researched at runtime**, never baked into the skill as permanent truth.
- Bump `CHANGELOG.md` for every behavior change.
- Review reference examples quarterly so they do not fossilize.

## License

MIT — see [LICENSE](LICENSE).
