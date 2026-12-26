# Memory — What Understands Remembers About You

Local, evidence-based, tiny. **Not** prompts, chats, transcripts, code, or project notes — only:

- **`meaning`** (default) — what this person means by a word: "colorful" → multi-accent palette, not rainbow flashing.
- **`preference`** — how they like to work: "two-demos-first" → show two demo variants before building; "explain-why" → say why each question matters.

Never store: prompts, conversation summaries, code, names, contact details, secrets, tokens, other people's data, or anything not explicitly confirmed/corrected.

## Where & size

| Scope | Path |
|---|---|
| Global (you, all projects) | `~/.understands/preferences.json` (or `$UNDERSTANDS_HOME`) |
| Project (overrides global for same term+domain) | `<repo>/.understands/preferences.json` |

Compact JSON, one line. Caps per file: **200 entries**, 3 means, 3 avoid-notes, 140 chars each, 120 chars evidence; auto-clip, de-dupe, prune lower-confidence/older. Typical memory 1–3 KB; it cannot reach GBs. `stats` shows size; `compact` prunes + rewrites with byte savings. Structural compression only — never translate meanings into cryptic shorthand. Shared/cross-device: ask the user where (point `UNDERSTANDS_HOME` at a private synced folder); never upload on your own.

## Entry shape

```json
{"term":"colorful","domain":"web","means":["multi-accent palette: primary + secondary + 1-2 accents"],"avoid":["rainbow flashing"],"evidence":"user: not that purple slop, use more colors","confidence":0.9,"updated":"2026-12-26"}
{"term":"two-demos-first","kind":"preference","means":["show two demo variants before building"],"confidence":0.9,"updated":"2026-12-26"}
```

`kind` omitted for meaning; `domain` optional (empty = any); `confidence` 0.9+ explicit correction/confirmation, ~0.8 repeated independent choice; **never record a guess**.

## Commands (from this skill's folder)

```bash
python scripts/memory.py resolve "colorful" --domain web [--kind meaning|preference] [--json]
python scripts/memory.py set "colorful" --means "…" --avoid "…" --domain web --evidence "user: …" --confidence 0.9
python scripts/memory.py set "two-demos-first" --kind preference --means "show two demo variants before building" --evidence "user: …"
python scripts/memory.py profile        # working-style preferences only
python scripts/memory.py list [--kind meaning|preference] [--json]
python scripts/memory.py compact | stats | path | forget "colorful" [--domain web]
```

Env: `UNDERSTANDS_HOME` (override dir), `UNDERSTANDS_MEMORY=off` (no writes). No Python? Edit the JSON files directly with the tool, same shape.

## When to write

Only: explicit correction/correction of a term → `set` with `--avoid`; explicit confirmation of a non-obvious interpretation → `set`; same preference chosen independently twice → `set --kind preference --confidence 0.8` and say so. Never from own guesses, one accepted demo for another reason, generic domain facts, or sensitive data.

## Hygiene & use

- **Latest explicit user words beat stale memory.** Follow the user, then update/forget.
- **Silence is not feedback.** Never infer from "continue" or no reply.
- Conflict → follow user, ask one clarifying question before overwriting.
- "Forget that" → delete immediately; don't re-add without new confirmation.
- On non-trivial tasks: `resolve` triage hits / relevant terms, `profile` for working style; say briefly what you applied.
- After delivery: one-question retro ("what should I keep/change next time?"); save only explicit answers, with short evidence.
- Show applied preferences in the brief; `compact` occasionally.
