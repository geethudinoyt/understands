# Memory — Remember What This Person Means

Memory is **local, explicit, and evidence-based**. It is not a summary of the conversation; it is a dictionary of meanings the user has confirmed or corrected.

## Where it lives

| Scope | Path | Use |
|---|---|---|
| Global (this user, all projects) | `~/.intent-translator/preferences.json` | Personal vocabulary that travels: "colorful", "clean", "lowercase me" |
| Project (this repo, overrides global) | `<repo>/.intent-translator/preferences.json` | Domain/project-specific meanings: "brand color is X", "in this repo, 'the app' means mobile client" |

Precedence: **project entry > global entry**. Both are plain JSON, human-editable, easy to delete. Never store secrets, tokens, passwords, or other people's personal data.

## Entry shape

```json
{
  "term": "colorful",
  "domain": "web",
  "scope": "global",
  "means": ["multi-accent palette: primary + secondary + 1-2 accents"],
  "avoid": ["rainbow flashing", "single-hue everywhere"],
  "evidence": "user: 'not like that purple slop, use more colors'",
  "confidence": 0.9,
  "added": "2026-12-26",
  "updated": "2026-12-26"
}
```

- `domain` may be `""` (any domain), `web`, `mobile`, `architecture`, `writing`, etc.
- `confidence`: 0.9+ explicit correction/confirmation; 0.7 confirmation by accepting a demo; do not record guesses at all.
- `evidence` is required — a short quote or paraphrase of the user's own words.

## When to write

Write only when one of these happens:

1. **Explicit correction:** "No, by colorful I mean multiple colors, not rainbow flashing." → `set` with `--avoid`.
2. **Explicit confirmation** of a non-obvious interpretation: user accepts "comic book = bold outlines, halftone, flat colors" → `set`.
3. **Repeated choice:** the same preference chosen independently twice → `set` with confidence 0.8.

Never write:

- from your own guess or default;
- from a single demo the user accepted for a different reason;
- generic facts about the domain (those belong in references, not memory);
- anything sensitive.

## Commands

Run from this skill's folder (path is relative to the skill directory):

```bash
python scripts/memory.py resolve "colorful" --domain web
python scripts/memory.py resolve "comic book"
python scripts/memory.py set "colorful" \
  --means "multi-accent palette: primary + secondary + 1-2 accents" \
  --avoid "rainbow flashing" \
  --domain web --evidence "user: 'not that purple slop, use more colors'" --confidence 0.9
python scripts/memory.py list
python scripts/memory.py forget "colorful" --domain web
```

Optional env vars:

- `INTENT_TRANSLATOR_HOME` — override the global directory.
- `INTENT_TRANSLATOR_MEMORY=off` — the skill should not read or write memory in this session.

## When Python is unavailable

Read/write the JSON files directly with the file tool, preserving the shape above. If a file does not exist, create it with `{"version": 1, "entries": []}`.

## How the skill should use memory

- On every non-trivial task, `resolve` the fuzzy terms the user used before acting.
- If a preference applies, **say so briefly** ("Using your 'colorful' = multi-accent palette") — the user sees the system learning.
- If the user contradicts memory ("today colorful should be neon"), use today's meaning, then update the entry with evidence.
- If memory disagrees with an explicit instruction, the instruction wins. Memory is a default, not a leash.
- Respect "forget that" / "don't remember this" immediately and delete the entry.
