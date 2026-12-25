# Intent Translator

A portable **agent skill** that turns messy, human prompts into precise intent — then builds the right thing, shows its work, and learns the user's vocabulary.

> "Make it colorful." "Don't make it AI slop." "Make it like a comic book." "Improve SEO."
> Every one of those means something specific. This skill decodes them.

## What it does

1. **Restates** your intent in one or two lines before touching anything.
2. **Checks your memory** — what *you* mean by "colorful" (multi-accent palette, not rainbow flashing).
3. **Asks only when it matters** — structured multiple-choice questions, batched, never buried in prose.
4. **Shows instead of asking** — two tiny HTML demos for visual ambiguity, consequence lists for architecture forks.
5. **Researches the present** — current best practice (e.g. `llms.txt` for AI discoverability) instead of a stale checklist.
6. **States its assumptions** — the translated brief + what it decoded.
7. **Verifies** against the brief, not just "it compiles".
8. **Learns** from your corrections — stored locally, only with evidence, never from guesses.

## Files

| File | Purpose |
|---|---|
| `SKILL.md` | The skill itself — the loop, question rules, anti-patterns |
| `reference/fuzzy-terms.md` | Vague word → concrete requirement table |
| `reference/questioning.md` | When/how to ask, A/B demos, architecture forks |
| `reference/research.md` | Research triggers and stale-practice trap |
| `reference/verification.md` | Definition of done and testing discipline |
| `reference/memory.md` | Preference schema, scopes, learning rules |
| `reference/design-references.md` | Visual direction starting points |
| `templates/brief.md` | Translated brief template |
| `examples/` | Worked examples (purple slop, comic book) |
| `scripts/memory.py` | Local preference memory CLI — Python 3 stdlib only |

Minimum version: `SKILL.md` + one reference + `scripts/memory.py`.

## Install

Requires Python 3.8+ for the memory script (optional — the agent can also read/write the JSON directly).

### Claude Code

```bash
# personal (all projects)
git clone https://github.com/geethudinoyt/intent-translator.git ~/.claude/skills/intent-translator

# or project-scoped
git clone https://github.com/geethudinoyt/intent-translator.git .claude/skills/intent-translator
```

### OpenCode

```bash
# personal
git clone https://github.com/geethudinoyt/intent-translator.git ~/.config/opencode/skills/intent-translator
# Windows: %USERPROFILE%\.config\opencode\skills\intent-translator

# or project-scoped
git clone https://github.com/geethudinoyt/intent-translator.git .opencode/skills/intent-translator
```

### Other agents

Any agent that supports `SKILL.md` (Codex, Cursor, Gemini CLI, etc.) — copy the folder into its skills directory. If your agent has no skills support, put the folder at `skills/intent-translator/` in your repo and add this line to `AGENTS.md` / `.cursorrules` / your system prompt:

```
Before every task, read and apply skills/intent-translator/SKILL.md.
```

### Make it always-on

Skills are model-invoked. To raise the odds it loads every session, add the line above to `AGENTS.md` / `CLAUDE.md`, or inject it via a plugin/hook system-prompt transform if your agent supports one.

## Memory

Preferences live in two places, project wins over global:

- global: `~/.intent-translator/preferences.json`
- project: `.intent-translator/preferences.json` in the repo root

```bash
python scripts/memory.py resolve "colorful" --domain web
# → finds: means: multi-accent palette... / avoid: rainbow flashing

python scripts/memory.py set "colorful" \
  --means "multi-accent palette: primary + secondary + 1-2 accents" \
  --avoid "rainbow flashing, single hue everywhere" \
  --domain web --evidence "user: 'not like that purple slop, use more colors'"

python scripts/memory.py list
python scripts/memory.py forget "colorful" --domain web
```

`set` should only be called after an explicit user correction or confirmation. A guess is not a preference.

## Update policy

This skill is meant to be **alive**:

- The decoding tables grow via community PRs — one fuzzy word at a time.
- Fast-moving facts are **researched at runtime**, never baked into the skill as permanent truth.
- Bump `CHANGELOG.md` for every behavior change.
- Review reference examples quarterly so they do not fossilize.

## License

MIT — see [LICENSE](LICENSE).
