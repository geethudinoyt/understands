# Memory — What Your Friend Remembers About Your Meaning

Memory is **local, explicit, evidence-based, and tiny**. It is **not** a log of what the user prompted. It is not a summary of the conversation, not a transcript, not notes about the user, not code. It is only a small dictionary of **confirmed meanings**: *what this person means when they use a fuzzy word.*

## What goes in / what never goes in

**In:** a term the user uses ("colorful", "comic book", "clean", "lowercase me"), what they actually mean by it, what they explicitly do NOT mean, confidence, date, optional domain and a short evidence quote.

**Never in:** prompts, chat messages, conversation summaries, code, files, names, contact details, secrets, tokens, passwords, other people's data, or anything the user did not explicitly confirm/correct.

## Size budget (optimized on purpose)

- **Compact JSON, one line** — no pretty-printing.
- Hard caps per file: **200 entries**, **3 meanings**, **3 avoid-notes**, **140 chars** each, **120 chars** evidence. `set` clips and de-duplicates; older/low-confidence entries are auto-pruned when at the cap.
- Empty fields are omitted. `scope` is not stored in the entry — the file's location *is* the scope.
- A typical user memory is **1–3 KB**. Even a full 200-entry file stays tiny.
- `resolve` prints at most 5 matches; keep lookups narrow (`--domain`) to save context too.
- `python scripts/memory.py stats` shows entry count, bytes, and limits.

## Where it lives

| Scope | Path | Use |
|---|---|---|
| Global (this user, all projects) | `~/.understands/preferences.json` | Personal vocabulary that travels: "colorful", "clean", "lowercase me" |
| Project (this repo, overrides global) | `<repo>/.understands/preferences.json` | Project/domain-specific meanings |

Precedence: **project entry > global entry** for the same term + domain.

## Entry shape

```json
{"term":"colorful","domain":"web","means":["multi-accent palette: primary + secondary + 1-2 accents"],"avoid":["rainbow flashing"],"evidence":"user: not that purple slop, use more colors","confidence":0.9,"updated":"2026-12-26"}
```

- `domain` is optional (`web`, `mobile`, `architecture`, `writing`, …). Missing means "any domain".
- `avoid` and `evidence` are optional.
- `confidence`: 0.9+ explicit correction/confirmation; ~0.8 repeated independent choice; **never record a guess**.
- `evidence` is a short clip of the user's own words that justified saving it.

## When to write

Write only when one of these happens:

1. **Explicit correction:** "No, by colorful I mean multiple colors, not rainbow flashing." → `set` with `--avoid`.
2. **Explicit confirmation** of a non-obvious interpretation: user accepts "comic book = bold outlines, halftone, flat colors" → `set`.
3. **Repeated choice:** the same preference chosen independently twice → `set` with `--confidence 0.8`.

Never write from your own guess or default, from one demo accepted for another reason, generic domain facts (those belong in references), or anything sensitive.

## Commands

Run from this skill's folder (path relative to the skill directory). On Windows use `python scripts\memory.py` if needed.

```bash
python scripts/memory.py resolve "colorful" --domain web
python scripts/memory.py resolve "comic book"
python scripts/memory.py set "colorful" \
  --means "multi-accent palette: primary + secondary + 1-2 accents" \
  --avoid "rainbow flashing" \
  --domain web --evidence "user: not that purple slop, use more colors" --confidence 0.9
python scripts/memory.py list
python scripts/memory.py forget "colorful" --domain web
python scripts/memory.py stats
python scripts/memory.py path
```

There is no "remember the conversation" command, on purpose. If you find yourself wanting to store a prompt, don't.

Optional env vars:

- `UNDERSTANDS_HOME` — override the global directory (default `~/.understands`).
- `UNDERSTANDS_MEMORY=off` — the skill must not read or write memory in this session.

## When Python is unavailable

Read/write the JSON files directly with the file tool, keeping the compact shape above. If a file does not exist, create it with `{"version":1,"entries":[]}`.

## How the skill uses memory

- On every non-trivial task, `resolve` the fuzzy terms the user used before acting.
- If a meaning applies, **say so briefly** ("Using your 'colorful' = multi-accent palette") — the user sees the system learning.
- If the user contradicts memory ("today colorful should be neon"), use today's meaning and update the entry with evidence.
- An explicit instruction always beats memory. Memory is a default, not a leash.
- "Forget that" / "don't remember this" → delete the entry immediately (and never re-add it without new confirmation).
