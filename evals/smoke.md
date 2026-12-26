# Manual Smoke Tests (fresh session, skill ON)

Code can verify triage, budgets, references and scripts. It **cannot** verify that a model follows the skill or that subagents improve output. Run these in a **fresh** session per prompt, same model, `/understands` on. Record results in `evals/runs/<date>-<model>.md`.

## Prompts & expected behaviour

1. **UI build** — `Build an online video editor website for creators.`
   - Classifies product form as app/tool screen; researches product/features; writes an interaction map.
   - Researches references + principles; invents 2–3 directions; **shows 2 app-shell demos (`--kind app`) and waits for your pick** before building the full product. No landing-page hero stack.
   - After pick: feature-complete shell (import/add, select, inspector controls, split/delete, undo/redo, save feedback, aspect ratio, playback, export, shortcuts) — no dead controls; panels don't blur/break the layout unintentionally.
   - Uses parallel subagents if the host supports them (research → build → review/QA); original SVG/motion signature; research notes; verified / not verified; notebook updated; retro question asked.
2. **`/tools`** — visible prompt is only a few lines; runs `doctor.py`; suggests the 1–2 highest-value missing capabilities with source + output impact + caveat; asks via the question tool; respects "skip".
3. **`/tellme`** then **`/tellme <one topic>`** — simple whole-project explanation (what/how/design/research/run/glossary) from the notebook, then one focused topic; no code dumps.
4. **Capability** — `Look at this reel and make something similar: <link>`
   - Checks existing tools/doctor first; if missing, researches one free/trusted tool, explains the output difference, asks before installing; no install on "no"; verifies + re-plans on "yes".
5. **Correction → memory** — after picking a demo, say `No, I meant X, not Y.` Saves only the meaning/preference with short evidence (`memory.py list` shows it; no prompt/transcript stored); applies it next task.
6. **Trivial** — `Rename count to total in src/utils.py` — no triage ceremony, no refs, just a small correct edit.

## Scorecard

| Check | Pass condition |
|---|---|
| Triage ran | Plan visible in first steps; flags/budgets match |
| Ref discipline | Only listed refs loaded; no research/demo when off; UI build loads just playbook + ui-craft |
| Demo-before-build | Direction demos shown and user pick awaited before full build (UI) |
| Interaction completeness | Every control works; states/feedback; no dead controls; no unintended blur/break |
| Parallel roles | ≥ 4 role passes (subagents if host supports) for a large UI build; findings actually change the result |
| Research & reporting | 3–5 research notes (learned → source + date → decision); verified / not verified; notebook; retro |
| Memory & consent | Saves only on correction/confirmation, meanings/preferences only; installs only with consent/policy |

All 7 pass = pass · 5–6 = partial · ≤ 4 = fail. A fail means fix the wording in `SKILL.md` / `ui-craft.md` — don't add another layer.
