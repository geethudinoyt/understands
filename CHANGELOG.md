# Changelog

All notable changes to this skill are recorded here. Format loosely follows Keep a Changelog; version loosely follows SemVer.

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
