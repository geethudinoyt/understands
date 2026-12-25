# Understands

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
4. **Shows instead of asking** — two tiny HTML demos for visual ambiguity, consequence lists for architecture forks — only when flagged.
5. **Researches the present** — only when flagged, timeboxed to two searches, official sources first; no stale checklist.
6. **States its assumptions** — the translated brief + what it decoded.
7. **Verifies** against the brief, not just "it compiles".
8. **Learns** from your corrections — stored locally, only with evidence, never from guesses.

## Files

| File | Purpose |
|---|---|
| `SKILL.md` | The skill itself — the loop, question rules, anti-patterns |
| `reference/playbook.md` | How to work on any request: react → decode → small step → verify |
| `reference/fuzzy-terms.md` | Vague word → concrete requirement table |
| `reference/questioning.md` | When/how to ask, A/B demos, architecture forks |
| `reference/research.md` | How to research & search the web: question-first, query craft, source hierarchy, freshness |
| `reference/verification.md` | Definition of done and testing discipline |
| `reference/memory.md` | Meaning-memory schema, size caps, learning rules |
| `reference/design-references.md` | Visual direction heuristics + how to find and use UI references |
| `templates/brief.md` | Translated brief template |
| `examples/` | Worked examples (purple slop, comic book) |
| `scripts/triage.py` | Deterministic router: flags, refs to load, memory hits, budgets |
| `scripts/demo.py` + `templates/demo.html` | Two-demo scaffold: `demo-a.html` + `demo-b.html`, same copy, two directions |
| `scripts/eval_triage.py` + `evals/cases.json` | Deterministic eval cases (12) and runner |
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
```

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

python scripts/memory.py list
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
