# Changelog

All notable changes to this skill are recorded here. Format loosely follows Keep a Changelog; version loosely follows SemVer.

## [0.16.0] — 2026-12-26

### Release — one-command verification + manual smoke protocol
- `scripts/verify.py`: runs unit tests → deterministic triage evals → skill audit in one command, prints PASS/FAIL summary, exits non-zero on any failure.
- `evals/smoke.md`: manual behavioural smoke tests for a fresh session (UI build, `/tools`, `/tellme`, capability reel, correction→memory, trivial edit) with a 7-check scorecard — what code cannot verify.
- `ci/tests.yml` now calls `python scripts/verify.py`.
- VERSION 0.16.0; git tag + GitHub release.
- **Slash commands in every host:** installer now supports **Command Code** (`~/.commandcode/skills` + `commands/*.md` with `$ARGUMENTS`, companions; `/skill:<name>` fallback), **Gemini CLI** (TOML commands + skills), **Cursor** (plain-markdown commands + skills + rule), **Codex** (skills `$understands` / `$tellme` / `$tools` + companions) and **Antigravity** (skill + companion skills), alongside OpenCode and Claude Code. Command files are generated with the installed absolute paths. 10 installer tests.
- **Install by prompt:** `scripts/install.py` + `INSTALL.md` + `tests/test_install.py` — host-aware installer (OpenCode · Claude Code · Antigravity · Codex · Cursor · generic AGENTS.md agents) with a copyable one-prompt install on the website's "Any agent" tab. Copies the skill, installs commands (OpenCode/Claude Code) or Antigravity companion skills (`tellme`, `tools`), appends an idempotent pointer to `AGENTS.md`/`CLAUDE.md`, prints the verify command. `--scope project` supported; `--host auto` detects from environment markers.
- `site/og.png` + OG/Twitter meta tags (1200×630 PNG, 127 KB) so WhatsApp / iMessage / Twitter link previews render the mascot card (SVG OG images are not reliably rendered by those crawlers).
- `site/`: landing page for the skill at **https://understands.pages.dev** (Cloudflare Pages direct upload, project `understands`) — "Field Notes / Translation Desk" direction, live triage preview, original SVG diagrams, install tabs/copy, FAQ, `llms.txt`/`robots.txt`/`sitemap.xml`/404/`_headers`; built with the skill's own UI loop and verified with Playwright (desktop + mobile, reduced-motion, interactions). Repo homepage set to the site.
- Summary of the 0.14→0.16 run: audit harness (0.14) → sharper triage with app/CLI guards + false-positive pruning, 18 evals (0.15) → verification runner, smoke protocol, release 0.16.

## [0.15.0] — 2026-12-26

### Changed — sharper triage heuristics
- UI builds now detected without the word "website": added `app` and `application` to UI targets; added a `NON_UI_TARGETS` guard (cli, command line, terminal tool, library, package…) so CLI/library builds don't trigger the UI pass.
- Capability signals pruned of low-signal feature words that caused false positives (`calendar`, `csv`, `excel file`, `send email`, `telegram`, `whatsapp`, `plugin`); kept media/file/capability tokens.
- Evals: 3 new cases — `ui-build-social-app` (UI detected, app-shell demos), `cli-build-not-ui` (no UI pass for CLI), `calendar-feature-not-capability` (no false capability) → 18 total; all pass.

## [0.14.0] — 2026-12-26

### Added — verification harness
- `VERSION` file.
- `scripts/audit.py` (+ `tests/test_audit.py`): measures instruction words/lines/estimated tokens loaded per request profile (ui_build, visual, architecture, research, capability, trivial = SKILL.md + triage-listed refs), enforces word budgets (ui_build ≤ 4200), checks every referenced `reference|scripts|templates|commands` path in SKILL/reference/commands exists, checks command body length ≤ 8 lines + frontmatter, checks SKILL frontmatter name/description length, prints OK/FAIL, `--json`.
- Regression guard: tests fail if instruction load bloats past budget, a ref goes missing, or a slash command grows long again.

## [0.13.0] — 2026-12-26

### Changed — the squeeze (less instruction weight, same behaviour)
- **UI instruction load cut ~70%:** from 689 lines / 11,643 words (~15.7k tokens across 7 files) to **203 lines / 3,592 words (~4.8k tokens: `SKILL.md` + `playbook.md` + `ui-craft.md`)**. `visual-craft.md` is now on-demand depth only; `questioning.md` loads for architecture; `fuzzy-terms.md` only for vague/visual words.
- `SKILL.md` squeezed to 72 lines: triage → loop → questions → rules/anti-patterns → token discipline → references.
- `ui-craft.md` squeezed to 88 lines while keeping: product form; product/feature research; interaction map & feature-complete vertical slice; source categories; direction cards + AI-slop/logo-swap/surface audits; blank app/page demos + wait for pick; **parallel subagents** (role catalogue R1–R8 research · B1–B6 build · V1–V7 review; medium builds 4–6 passes; large up to 4+4+4 = 8–12 role passes; protocol + 2-round cap + sequential fallback); vision/QA; report.
- `playbook.md`, `questioning.md`, `research.md`, `memory.md`, `capability-research.md`, `fuzzy-terms.md`, `visual-craft.md` rewritten compact (~30–60 lines each).
- Removed `reference/orchestration.md`, `reference/design-references.md`, `reference/verification.md` (merged into `ui-craft.md` / `playbook.md`).
- `scripts/triage.py`: slimmer ref sets (`ui_plan` → playbook + ui-craft; visual → + fuzzy-terms; arch → + questioning; research → + research; capability → + capability-research; learn → + memory) and short next-step lines.
- Evals/cases updated for the slim ref sets (15/15 pass); 39/39 unit tests pass.

## [0.12.1] — 2026-12-26

### Changed
- Slash commands are now short: `/tools`, `/tellme`, `/understands` templates are 3–7 lines and delegate the detailed workflow to `reference/tools.md` and `reference/tellme.md` — no more wall of prompt text on screen when invoked.
- `/tools` workflow adds a brevity rule: pre-question message ≤ 6 short lines (candidate + source, one line output impact, one line caveat) and no repeating the same details in prose and question; respects `auto-low-risk` policy.

## [0.12.0] — 2026-12-26

### Added — product form, interaction completeness, parallel roles
- `reference/orchestration.md`: role catalogue — Research (R1–R8: category/features, visual refs, principles/patterns, type/colour, UX/flow, motion, tech/capability, a11y/content), Build (B1–B6: IA/layout, visual tokens, interaction/UX, SVG art, motion, copy), Review (V1–V7: design critic, UX/functionality tester, red-team/bug hunter, a11y auditor, performance, coherence verifier, fixer/integrator); team-size table (up to 4 research + 4 build + 4 review for large builds; smaller for medium/small); shared-packet protocol; parallel read-only research → build (one writer per file) → parallel review → lead fixes; max 2 review rounds; sequential fallback ~ if no subagent support; no installs by subagents.
- `templates/demo-app.html` + `scripts/demo.py --kind app|page`: app-shell wireframe (toolbar / left panel / work area / right panel / bottom panel) for tools/editors/dashboards; page wireframe for content sites — both blank/unstyled. Default page. New demo test for app kind.
- `reference/ui-craft.md`: TL;DR first; **product form** choice (marketing page vs app/tool screen — never a hero landing page for a tool); **interaction map** + feature-complete vertical slice (every mapped control wired, real state/persistence/feedback, no dead buttons); interaction QA (click every control; panels/overlays must not blur/break layout; Escape/focus return); alternative demo-kinds; orchestration pointer; parallel roles summary.
- `reference/visual-craft.md`: TL;DR added.
- **Triage**: `ui_plan` now sets `demo=yes` too — UI builds get 2–3 direction demos and the agent waits for the pick (no more direct full build). Demo next-step mentions `--kind app` and "do not build before the user picks". `ui_plan` refs add `orchestration.md`; next-step lists product form → interaction map → refs → directions → audits → parallel roles → app-shell demos → craft.
- `SKILL.md`: UI bullet, anti-patterns, references table updated (landing-page-for-tool, build-before-choice, dead controls, overlay-blur bugs forbidden).
- `playbook.md`: red-team step includes physical click-through of every control + role passes.
- Eval `ui-build-online-editor`: now expects `demo=true`, `demos_max=2`, `orchestration.md` ref; rubric expanded to 6 checks (product form, interaction map, app-shell demos before building, feature-complete interactions, parallel roles, craft).
- README files table updated.

## [0.11.0] — 2026-12-26

### Added
- `scripts/doctor.py` (+ `tests/test_doctor.py`): read-only local capability report — executables on PATH, importable Python modules, MCP config files (server counts only, no secret values), notebook presence; `--json`, `--missing`.
- `scripts/mcp_config.py` (+ `tests/test_mcp_config.py`): safe reversible MCP config helper for OpenCode's `opencode.json` — `list`, `add <name> --command "..."` (local) / `--url ...` (remote), `remove`; auto-backup (`*.bak-understands-*`), refuses duplicates without `--replace`, atomic write, never prints env/header values, prints removal command.
- Slash command **`/tools`** (`commands/opencode/tools.md`, `commands/claude-code/tools.md`): runs doctor, reads project notebook, finds the 1–2 most valuable missing capabilities, researches one free/trusted candidate each, explains the output difference, asks consent, installs via host mechanics, verifies, states how to undo.
- **Install policy + budget mode** in `scripts/toggle.py`: `policy [ask|auto-low-risk]` (auto-install only for free+open-source+local+no-key+standard+reversible; everything else asks) and `mode [standard|quick]` (budgets 2/4/3 → 1/2/1). Triage now outputs `capability_search_budget` (3; quick 1), `mode`, `install_policy`, and `cap_searches`/`policy` lines.
- `ci/tests.yml` workflow template + README CI note (copy to `.github/workflows/`).
- Evals: capability cases expect `capability_search_budget: 3`; eval runner compares it.
- `tests/test_toggle.py`: policy/mode state + quick-mode budget assertions.

### Changed
- `reference/capability-research.md`: doctor-first check, install policy section, OpenCode MCP helper usage, keep untrusted-data/consent rules.
- `SKILL.md`: references table and capability token budget updated.
- README: tools/policy/mode section, `/tools` install lines, file table.

## [0.10.1] — 2026-12-26

### Changed
- Capability research hardened: verify host install mechanics from current CLI/docs (never recall syntax), back up config before edits, report exact removal steps, treat all tool/MCP/page output as untrusted data (no prompt-injection), reject over-privileged tools.
- Capability self-check rule: even if triage doesn't flag `capability`, a missing ability triggers the capability flow — never "I can't" before checking.
- Triage capability signals expanded (scrape/crawl/browser automation/playwright/transcribe/OCR/screen recording/image generation/TTS/video editing/CSV/email/calendar/telegram/whatsapp…).
- New deterministic eval case `capability-scrape` (15 total).

## [0.10.0] — 2026-12-26

### Added — closing the loop, continuity, explanation
- **Project notebook** (`scripts/notebook.py` + `templates/project.md`, `tests/test_notebook.py`): `.understands/project.md` (≤ ~2 KB) with goal/audience, constraints, chosen direction card + tokens, decisions, research ledger (claim — source — date), open questions, verified/not verified. Triage prints a `notebook:` hint; SKILL loop reads it first and creates/updates it.
- **`/tellme` slash command** (`commands/opencode/tellme.md`, `commands/claude-code/tellme.md`): explains a given topic, or the whole project when left blank — simple words, language mix, research notes, glossary, verified/not verified.
- **Red-team gate** in SKILL step 9 / playbook / ui-craft / visual-craft: before "done", critique against brief + definition of done (what's rejected/generic/broken/unverified), fix top 3; self-score high-stakes and iterate once if needed.
- **Research notes in every report** (3–5 bullets: learned → source + date → how it changed a decision) + research ledger in notebook.
- **Mini retro** (SKILL step 12): one calibrated structured question after taste/utility delivery ("what should I keep/change next time?"); save only explicit answers; two consistent choices → preference confidence 0.8; never infer from silence.
- **Understanding check** (questioning.md/playbook): 3-line restatement + "something's off — correct me" option before high-stakes work; read repo/files/memory/notebook before asking; anti-goals & discovery gaps; mirror the user's language/vocabulary.
- **Signature deliverables** (ui-craft/visual-craft): every UI direction ships one original visual asset (SVG icon family / illustration / motif / component) and one purposeful motion moment with reduced-motion fallback + one line "what makes this ours, not a clone"; tokens recorded in notebook.
- **Scope & plan discipline**: phases/checkpoints, vertical slice first, out-of-scope named, stop at budgets (playbook §1/§6).
- **Memory hygiene** (memory.md): latest explicit words beat stale memory; repeated confirmations raise confidence; conflict → follow user + one question; silence is not feedback; forget on request; show applied preferences; compact regularly.
- Behavioural eval rubric rows added: red-team + research notes, notebook + signature, mini retro.

## [0.9.0] — 2026-12-26

### Added — deeper research + craft (method, no fixed recipes)
- `reference/visual-craft.md`: how to research and apply colour theory/palette roles/contrast, typography pairing/scale, layout/spacing/hierarchy, **original SVG icons & illustration**, **keyframes/interaction motion** (easing, choreography, performance, reduced-motion), imagery/texture, and finish/verification.
- `reference/ui-craft.md` rewritten: product & feature-landscape research (table stakes / differentiators / traps; keep-adapt-drop; original feature ideas; flows before screens), learning design principles from current sources, component-level research (e.g. how real products design/animate a like button), 3-ring reference board, direction cards, **logo-swap test**, **tool-vs-marketing surface rule** (utility leads for tools; work area dominates; identity via type/accent/SVG/copy/micro-interaction), AI-slop audit, blank-scaffold demos, vision loop, report.
- `reference/design-references.md`: "Where references, principles and tools live" — categories of continuously-updated platforms (inspiration, real product flows, design systems, theory, type, colour, SVG/illustration, motion, code components, new stacks, MCP/skills/tool registries) with search approach.
- `reference/capability-research.md`: proposals must explain **what the tool/MCP changes for the output** (concrete effect, without-it fallback, cost/privacy); prefer free/open-source/local tools; consent before install.
- Triage: `ui_plan` refs now include `visual-craft.md`; `ui_search_budget` = 4; next-step text covers product/feature/principles/references/craft/audits.
- Eval `ui-build-online-editor` updated (budget 4, visual-craft ref, 5 rubric lines incl. product research, logo-swap, surface rule, SVG/motion craft).

## [0.8.0] — 2026-12-26

### Changed — creativity & research
- **Removed the two baked demo presets** (editorial warm / neo-brutalist). `templates/demo.html` is now a blank, unstyled wireframe ("BLANK CANVAS", no palette/fonts/layout direction); `scripts/demo.py` creates N (default 2, `--count` up to 8) blank same-copy demos — the agent designs each direction itself.
- `reference/ui-craft.md` rewritten: 3-ring reference research (category leaders / adjacent best-in-class / wildcard) targeting 5–7 refs, reference board ("what it does / why it works / quality to borrow / do not copy"), invent 2–3 direction cards, pick the 2 best-fitting for the brief (not favourites), diversity rule (≥4 of 6 axes; colour-only swaps are not two options), "try again" = fresh research round.
- `reference/design-references.md` rewritten as method-only: removed the named style heuristics/examples; universal baseline + how to find references + how to synthesize directions.
- `reference/questioning.md`: visual section now research → invent → design → ask (this / that / try again / something else); removed example style options.
- `SKILL.md`: loop/anti-patterns/token discipline updated (no preset shelf, no default-look reuse, scaffold is blank, UI budget 3).
- Triage: `ui_search_budget` raised to 3 for `ui_plan`; demo next-step text updated.
- Evals/README/playbook updated; eval case `ui-build-online-editor` now expects 3 UI searches + direction diversity rubric.
- `tests/test_demo.py` rewritten for the blank-canvas scaffold (5 tests).

## [0.7.0] — 2026-12-26

### Added
- `reference/ui-craft.md`: proactive UI pass — think (5-line brief + direction card) → category UI research on real products → AI-slop audit → vision/screenshot loop (fallback: DOM/CSS inspection) → system build → verify.
- `reference/capability-research.md`: missing capability loop — check existing tools → research one tool/skill/MCP → judge trust → propose to user → **consent before install** → verify on a small sample → re-plan. Budget: ≤2 searches, 1 proposal.
- `scripts/toggle.py`: persistent on/off switch (`~/.understands/state.json`, `UNDERSTANDS_ENABLED=off` override); triage honours it and prints `understands: off`.
- Slash commands: `commands/opencode/understands.md`, `commands/claude-code/understands.md` (`/understands` toggles).
- Memory kinds: `--kind meaning|preference`; `profile` command for working-style preferences; `compact` command (prune + byte savings). Growth answer: hard caps mean memory cannot reach GBs; structural compression only, never lossy translation; shared storage via user-chosen `UNDERSTANDS_HOME`.
- Triage flags `ui_plan` (build verb + UI target detected, even without "design" words) and `capability` (reel/video/PDF/Figma/etc.), with `ui_search_budget=2` and `questions_max` rules.
- Evals: 2 new cases — `ui-build-online-editor`, `capability-reel` (14 total).
- Tests: `tests/test_toggle.py` + preference/profile/compact test (23 total).

### Changed
- `reference/questioning.md`: confidence/ask/delegate rules; every question must say why it matters; user unsure → research options; user says "you decide" → decide + rationale.
- `reference/playbook.md` + `reference/research.md`: bounded think-before-building pass, triangulation/parallel queries, vision pointer.
- `SKILL.md`: loop updated for `ui_plan`, `capability`, profile memory, confidence rules, new token-discipline rows, new anti-patterns.

## [0.6.0] — 2026-12-26

### Added
- `scripts/demo.py` + `templates/demo.html`: one-command two-demo scaffold (`demo-a.html` editorial warm, `demo-b.html` neo-brutalist) with the same copy, direction driven by CSS variables; refuses overwrite without `--force`; `--json` output.
- `evals/cases.json` (12 cases) + `scripts/eval_triage.py`: deterministic evals for trivial/flags/budgets/refs, isolated from real memory.
- `tests/test_demo.py` (4 tests), `tests/test_evals.py` (runs all eval cases).
- `evals/README.md` + `evals/runs/TEMPLATE.md`: behavioural eval protocol (7 checks per case, per model).
- Triage next-step for `demo=yes` now points to `scripts/demo.py`.

### Changed
- Triage vague list no longer has over-broad `fix the` / `make the`; added Postgres/SQLite/MySQL/Mongo/Redis to architecture signals.
- `SKILL.md` step 5 and `reference/questioning.md` reference the demo scaffold.

## [0.5.0] — 2026-12-26

### Added
- `reference/playbook.md`: general method for any request (reaction protocol, decoding intent, how to get better output from the same model, codebase habits, generalization rule).
- `reference/research.md` rewritten as a **how-to**: question-first research, query craft (`site:`, quotes, year, `after:`), source hierarchy, red/green flags, freshness tactics, how to report research.
- `reference/design-references.md`: how to find and use UI references (search patterns, showcase/docs/icon/font/color sources, extraction into a direction card, two-demo workflow).
- Triage now adds `reference/playbook.md` to every non-trivial plan.

## [0.4.0] — 2026-12-26

### Added
- `scripts/triage.py`: cheap deterministic router run once per non-trivial request. Prints flags (`ask`, `demo`, `research`, `learn`), only the reference files to load, memory hits, and budgets (questions, demos, searches). Trivial requests return `trivial: yes`.
- `tests/test_triage.py`: 7 unit tests (visual→2 demos, architecture→ask only, SEO→research only, trivial→skip, correction→learn, memory hits, compact JSON).
- `SKILL.md`: Step 0 triage + "Token discipline" table.

### Changed
- Research, 2-demo option, questions, and memory writes are now **gated** by the triage plan — no tokens spent when the plan says no.

## [0.3.0] — 2026-12-26

### Changed
- Renamed the skill to **understands**. Paths: `~/.understands/`, `.understands/`, env `UNDERSTANDS_HOME`, `UNDERSTANDS_MEMORY`.
- README note and SKILL.md voice updated for the new name.

## [0.2.0] — 2026-12-26

### Changed
- Working name is now **yaar** (friendly, easy to pronounce). Paths: `~/.yaar/`, `.yaar/`, env `YAAR_HOME`, `YAAR_MEMORY`.
- Memory is now explicitly **meaning-only**: a tiny dictionary of confirmed meanings, never prompts or chats.
- Memory file is compact one-line JSON; entries no longer store `scope`; empty fields are omitted.
- Size caps enforced on `set`: 200 entries/file, 3 meanings, 3 avoid-notes, 140 chars, 120 chars evidence; auto-clip, de-dupe, prune.
- `resolve --json` is compact; plain `resolve` prints at most 5 matches.

### Added
- `stats` command (entry count, bytes, limits).
- `tests/test_memory.py` unittest suite.
- "A note from the two of us" in README.

## [0.1.0] — 2026-12-26

### Added
- `SKILL.md`: the capture → restate → memory → classify → show/research → translate → brief → verify → learn loop.
- `reference/fuzzy-terms.md`: decoding table for common vague words.
- `reference/questioning.md`: when/how to ask, structured questions, A/B HTML demos, architecture forks.
- `reference/research.md`: research triggers and the stale-practice trap.
- `reference/verification.md`: definition of done and what to report as unverified.
- `reference/memory.md`: preference schema, scoping, learning rules.
- `reference/design-references.md`: visual direction heuristics.
- `templates/brief.md`: translated brief + assumptions template.
- `examples/`: worked examples for purple AI slop and comic-book style.
- `scripts/memory.py`: local preference memory CLI (Python stdlib only).
