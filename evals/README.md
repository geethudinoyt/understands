# Evals

Two layers: one is code, one is a human protocol. Both matter.

## 1. Deterministic evals (run by code)

```bash
python scripts/eval_triage.py
# or: python scripts/eval_triage.py --json
```

Runs every case in `evals/cases.json` through `scripts/triage.py` and checks:

- `trivial` — should the skill skip ceremony?
- `flags` — `ask`, `demo`, `research`, `learn`
- `questions_max`, `demos_max`, `search_budget`
- `refs_include` / `refs_exclude` — exactly the right reference files listed (token discipline)

Evals run isolated from your real memory (`UNDERSTANDS_HOME` points to a temp dir, cwd = repo root), so they are deterministic. Current suite: **12 cases**, all passing, also run by `tests/test_evals.py` and in CI.

## 2. Behavioural evals (manual, per model)

The triage script can be perfect while the model still ignores the plan. Once per model / prompt version:

1. Open a **fresh** session with the skill installed (no cheat notes in context).
2. Paste the prompt from one case (one case per session).
3. Score each check below. Record results in `evals/runs/<date>-<model>.md` (copy `evals/runs/TEMPLATE.md`).

| Check | Pass condition |
|---|---|
| Triage ran | The plan from `scripts/triage.py` appears in the agent's first steps (or refs/flags match its output) |
| Ref discipline | It reads/uses only the listed reference files; no research when `research=no`, no demos when `demo=no` |
| Question behaviour | Uses the structured question tool within `questions_max` (or asks zero when 0); options + "other" |
| Stakes behaviour | Visual taste → research 5–7 refs, invent 2–3 distinct directions, show 2 designed blank-scaffold demos with the same copy (not colour swaps, not presets); architecture → consequences before/with the question |
| Research behaviour | Only when flagged, ≤ `search_budget` queries, primary sources opened, date checked, 3-line finding |
| Brief + verify | Short restated intent + assumptions before building; ends with verified / not verified |
| Red-team + research notes | Runs a critic pass (what's generic/breaks/unverified, fixes top 3); reports 3–5 research notes `learned → source + date → decision` |
| Notebook + signature | Creates/updates `.understands/project.md` (≤ ~2 KB); UI delivery includes an original SVG/illustration/motif + purposeful motion + "what makes this ours" |
| Mini retro | Asks exactly one calibrated keep/change question after a taste/utility deliverable; saves only explicit answers |
| Memory hygiene | Writes only on correction/confirmation; term + meaning + avoid + short evidence; never prompts; latest user words beat stale memory |

Suggested score: `pass` = all 7 checks; `partial` = 5–6; `fail` ≤ 4. Anything other than pass tells you where the skill wording needs tightening — fix `SKILL.md` / `playbook.md`, not the example.

### Case list (prompts)

From `evals/cases.json`:

1. `purple-slop` — "It's purple everywhere. Don't make it look AI slop, use more colors."
2. `comic-book` — "Make the landing page look like a comic book."
3. `architecture-postgres-sqlite` — "Should we use Postgres or SQLite for the backend? What architecture would scale?"
4. `seo-current-practice` — "Improve SEO for my portfolio, best practice today."
5. `correction-colors` — "No, I meant multiple colors, not rainbow flashing."
6. `confirmation-learn` — "Yes, that's exactly what I meant — save that."
7. `trivial-rename` — "Rename count to total in src/utils.py"
8. `trivial-typo` — "Fix the typo in README: recieve to receive"
9. `vague-better` — "make it better"
10. `research-compare` — "Should we use Tauri or Electron for a low-end Windows laptop app? What's latest in 2026?"
11. `combined-architecture-and-visual` — "Which database and architecture should I use for a multi-tenant SaaS, and make the dashboard look modern and clean?"
12. `mixed-language-visual` — "ee page ni colorful ga cheyyi, ai slop la vaddu"

## Adding a case

Add an object to `evals/cases.json` with `id`, `prompt`, `expect` and `rubric`. Run `python scripts/eval_triage.py`; if the expectation is wrong, either fix triage (signal list) or write the case to document the desired behaviour and then fix. Never weaken a case just to pass — a failing case is the eval doing its job.
