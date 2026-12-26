# Memory — What Your Friend Remembers About You

Memory is **local, explicit, evidence-based, and tiny**. It is **not** a log of what the user prompted. Not a transcript, not a conversation summary, not notes about the person, not code. It stores only two kinds of confirmed understanding:

- **`meaning`** (default) — *what this person means* by a fuzzy word: "colorful" → multi-accent palette, not rainbow flashing.
- **`preference`** — *how this person likes to work*: "two-demos-first" → show two demo options before building; "explain-why" → say why each question matters before asking. Only explicit confirmations/corrections.

## What goes in / what never goes in

**In:** a term the user uses, what they actually mean by it (or how they want you to work), what they explicitly do NOT mean, confidence, date, optional domain, and a short evidence quote.

**Never in:** prompts, chat messages, conversation summaries, code, files, names, contact details, secrets, tokens, passwords, other people's data, or anything the user did not explicitly confirm/correct.

## Size budget (optimized on purpose)

- **Compact JSON, one line** — no pretty-printing.
- Hard caps per file: **200 entries**, **3 means**, **3 avoid-notes**, **140 chars** each, **120 chars** evidence. `set` clips and de-duplicates; lower-confidence/older entries are auto-pruned at the cap.
- Empty fields are omitted; `kind` is omitted for normal meanings; `scope` is not stored (file location is the scope).
- A typical user memory is **1–3 KB**; even a full 200-entry file stays tiny — **it cannot grow to gigabytes**. `stats` shows entries/bytes/limits; `compact` prunes and re-writes compactly, printing byte savings.
- Structural compression only: compact JSON, dedupe, caps. **Never compress by translating meanings into cryptic shorthand or another language** — nuance is the value; losing it costs more than bytes.
- If the user ever wants cross-device or shared memory, ask where to store it (e.g. a synced/private folder) and let them point `UNDERSTANDS_HOME` there. Never upload or exfiltrate memory on your own.
- `resolve` prints at most 5 matches; keep lookups narrow (`--domain`/`--kind`) to save context too.

## Where it lives

| Scope | Path | Use |
|---|---|---|
| Global (this user, all projects) | `~/.understands/preferences.json` | Personal vocabulary that travels: "colorful", "clean", "lowercase me" |
| Project (this repo, overrides global) | `<repo>/.understands/preferences.json` | Project/domain-specific meanings |

Precedence: **project entry > global entry** for the same term + domain.

## Entry shape

```json
{"term":"colorful","domain":"web","means":["multi-accent palette: primary + secondary + 1-2 accents"],"avoid":["rainbow flashing"],"evidence":"user: not that purple slop, use more colors","confidence":0.9,"updated":"2026-12-26"}
{"term":"two-demos-first","kind":"preference","means":["show two demo variants with the same copy before building"],"confidence":0.9,"updated":"2026-12-26"}
```

- `kind` is `meaning` (default, omitted) or `preference` (stored explicitly).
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

# working-style preference (confirmed, not guessed)
python scripts/memory.py set "two-demos-first" \
  --kind preference \
  --means "show two demo variants with the same copy before building" \
  --avoid "single take with no options" \
  --evidence "user: show me two options before you build" --confidence 0.9

python scripts/memory.py profile          # list saved working-style preferences
python scripts/memory.py list             # everything (meanings + preferences)
python scripts/memory.py compact          # prune + rewrite, show byte savings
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

## Memory hygiene

- **Latest explicit instruction beats stale memory.** The user's words today override an older saved entry; follow the user first, then update/forget the entry.
- **Repeated confirmations raise confidence:** the same kind of choice twice independently → save as a preference with `--confidence 0.8` and say so; explicit correction/confirmation → 0.9+.
- **Conflict:** if memory says one thing and the user says another, follow the user, ask one clarifying question before overwriting, and update with the new evidence.
- **Silence is not feedback.** Never infer a preference from the user not responding or clicking "continue".
- **Forget on request** immediately ("forget that", "don't remember this"); do not re-add without new confirmation.
- **Show applied preferences** in the brief when they shaped a decision ("using your preference: two options first").
- **Maintenance:** run `compact` after growth/large edits; `stats` should stay a few KB — caps prevent runaway size.
- **Never store** prompts, transcripts, project decisions (those live in the project notebook), secrets or personal data.

## How the skill uses memory

- On every non-trivial task, `resolve` the fuzzy terms the user used before acting; consult the triage plan's `memory` hits.
- Run `profile` when you are unsure how this user likes to be asked / shown options — apply saved preferences like a colleague's habits. Never invent a preference you did not save.
- After delivery (taste/utility work), ask the one-question mini retro ("what should I keep/change next time?") and save only explicit answers, with short evidence.
- If a meaning applies, **say so briefly** ("Using your 'colorful' = multi-accent palette") — the user sees the system learning.
- If the user contradicts memory ("today colorful should be neon"), use today's meaning and update the entry with evidence.
- An explicit instruction always beats memory. Memory is a default, not a leash.
- "Forget that" / "don't remember this" → delete the entry immediately (and never re-add it without new confirmation).
