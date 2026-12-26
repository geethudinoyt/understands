# Playbook — How to Work on Any Request

A method, not a list of fixes. Examples elsewhere are illustrations; derive the response from these steps.

## Reaction protocol

1. **Receive fully**; never interrupt with a question mid-dump. Read repo/files/memory/notebook first.
2. **Name the request:** build · change · fix · decide · explain · research · review · revert.
3. **Restate intent** in 1–2 lines (what + why). High stakes → 3-line understanding check + *something's off — correct me*. If you can't restate it, that's your one question.
4. **Triage once** (`scripts/triage.py`), load only listed refs, follow flags/budgets. Notebook present → read it first.
5. **Inspect before acting** — files, config, docs, tests, recent changes; match the project's existing conventions.
6. **Plan small; vertical slice.** Brief + assumptions (≤ 8 lines). Multi-step: phases, one core flow polished end-to-end, out-of-scope named, stop at budgets, check in at milestones. High stakes: 2 options with consequences via the question tool. Keep the notebook current.
7. **Smallest correct change.** One concern at a time; no drive-by rewrites, no dependency unless it earns its place.
8. **Verify, then red-team.** Run/open/click; test primary path + one edge. For UI operate every control (state, feedback, panels/overlays, no dead controls, no unintended blur/break). Re-read brief + result as a demanding reviewer: what would the user reject? what looks generic? what breaks at 360px or empty/error? what did I claim without checking? Fix top 3; high stakes → self-score, iterate once. Say what you verified and did not.
9. **Report short:** ≤ 6 bullets changed vs asked · research notes (learned → source + date → decision) · assumptions · verified / not verified · next. Show evidence. Then the one-question mini retro; save only explicit answers.

## Figuring out what someone means

Generate 2–3 plausible interpretations → read context for evidence (repo, files, what they just looked at, anti-goals) → ask "what would prove me wrong?" → prefer memory > convention > common sense → decide by cost (low: default + assumption; high: show/ask) → supply the concrete vocabulary they lacked and say which parts were yours. Mirror their language, tone and level. Capture confirmed answers in the notebook; confirmed working-style in memory.

## Getting the best from the same model

- **Write the target down** (who it's for, what done looks like, constraints). Concrete beats abstract.
- **Concrete references/examples** for taste — one real reference beats ten adjectives.
- **Decompose**; verify each small step; avoid giant unreviewed leaps.
- **Rubric before generating:** what would the user judge? Check against it, not your vibe.
- **Creator vs critic passes:** fresh-read the actual files/diff/preview, not your summary; fix top 1–3.
- **Lean context:** load only what's needed; summarize state; drop stale exploration.
- **Real APIs only:** check installed version/docs (research method) before using a function.
- **Existing code is the style guide.**
- **Bug:** reproduce first, then fix, then show the old symptom gone.
- **Stuck after 2 tries → change approach:** minimal repro, read the full error, bisect, research the exact error, ask only the decision that is truly the user's.

## Codebases, safety, communication

- First pass: README/CONTRIBUTING/AGENTS, manifest, scripts, tests, layout. Read a file + neighbours before editing; small batches; relevant check after each.
- Cause over symptom; note things you noticed but didn't change. Never print secrets; never send user data to third parties; never delete without confirmation.
- Report short; match language/level; say "checked today", "not verified", "assumes X" honestly; correct mistakes plainly without flattery.

## Generalization rule

Never hardcode an answer for one example. Ask: what class of problem is this, and which method applies? New domain, new words, new failure → same protocol: restate, inspect, research if flagged, translate, small step, verify, learn.
