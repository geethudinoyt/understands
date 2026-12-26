# Questioning, Demos and Forks

Asking is not the goal. **Asking when the wrong guess is expensive** is the goal. Everything else is a default you state and move on with.

## The cost test

Before asking, estimate:

> **Cost of a wrong guess** ≈ (how likely is my default wrong?) × (how expensive is it to redo?)

- Low × low → just do it, state the assumption in one line.
- High × expensive → ask or show before building.
- Uncertain about the user's taste → show a cheap demo instead of asking an abstract question.

Typical **high-stakes** choices: visual identity, public UX, architecture/stack, data model, security, money, deleting data, scope of a client deliverable.

Typical **low-stakes** choices: variable names, file layout, 50ms timing tweaks, copy on a draft, any default that is one line to change later.

## Use the structured question tool

OpenCode, Claude Code, Antigravity and others expose a multiple-choice question tool. **Use it as the default way to ask** — questions inside long prose get skimmed and the user replies "continue".

Rules:

- 1 round, at most **4 questions**, related things batched together.
- Each question has **concrete options** plus an escape hatch ("something else — tell me").
- The option labels describe the *direction* in a name + one line (structure, type voice, palette roles, signature) — never "variant B" or a bare colour name.
- Put the recommended option first when you have a reasoned default, and say why in one short line.
- Never ask a question the repo, web, or memory already answers.
- If the tool is unavailable, use a short numbered list with a single question, not five paragraphs.
- If the user ignores or skips the question, proceed with the stated default.

## Show, don't ask

### Visual ambiguity → research, invent directions, show 2–3 demos

For taste words ("colorful", "not AI slop", "make it pop", "modern", a style reference) do not ask the user to explain the adjective, and do not pull from a stored preset. **Research first** (`ui-craft.md`): collect 5–7 references for this brief from the category, an adjacent field, and a wildcard; extract qualities; then invent **2–3 genuinely different direction cards** and choose the 2 best-fitting (3 for big scope). See the direction-card shape and diversity rule in `ui-craft.md`.

**Blank scaffold** (no theme baked in — you design the directions):

```bash
python scripts/demo.py "<headline>" --subtitle "<same copy for every demo>" --count 2
```

This creates `demo-a.html`, `demo-b.html` (or `demo-c.html`) containing identical copy and an unstyled wireframe only. Replace each with your own HTML + CSS for its direction: different layout structure, type, palette roles, shape/elevation, imagery/texture and motion — not a colour swap. Keep the copy identical across demos. Or write the demo files yourself if you prefer.

Then ask via the structured question tool — use **the names you invented** and describe the direction in one line each:

- **Option A — <your invented name>:** <one line: structure + type voice + palette roles + signature>
- **Option B — <your invented name>:** <one line>
- **Try again:** "none of these — show me another round" (do a fresh research pass and invent a new round; don't tweak the rejected direction)
- **Something else:** "describe it or paste a reference"

Open the demos so the user can compare side by side. Never present two demos that differ only in colours or fonts; never ship the scaffold wireframe unstyled; never reuse the same look just because you liked it last time.

### Architecture ambiguity → consequences, then fork

Never present only "Option A vs Option B" with no outcomes. Write:

```
Option A — <name>
  You get: <what the user sees/gets>
  Cost: <speed to build, money, complexity, lock-in>
  Gives up: <what it makes hard later>

Option B — <name>
  You get: ...
  Cost: ...
  Gives up: ...

My recommendation: A, because <one sentence tied to your audience/constraints>.
```

Then ask "Which do you want — A, B, or something else?" (question tool). If you can cheaply prototype one to learn something, do that first and say what it showed.

### Unknown domain → research first, then ask fewer, better questions

If the user asks for something in a field you know only shallowly (or that moves fast), do a quick research pass (see `research.md`) before asking. Questions should show you did the homework. See `research.md` for the current-practice examples.

## Understanding check (before high-stakes work)

Before a costly build, show a 3-line restatement of what you believe the user wants (what / constraints / what done looks like) and ask in the question tool with options *Yes, go ahead* · *Something's off — correct me* (the user types the correction). This catches a misread before any tokens are spent on building. It is not a replacement for demos when taste is in scope.

## Questions that change the build (research context)

Before building something user-facing or non-trivial, know:

- Who is it for — hobby, paid client work, a company's product, a founder with a budget?
- Who is the audience, and on what devices/bandwidth (high-end, mid-range, low-end)?
- What does success look like — what is the one thing the user will judge?
- What are the **anti-goals** — what must it NOT be (the "not another Instagram clone" constraint)?
- What is out of scope / off-limits (budget, brand color, language, existing stack)?
- Are there references the user loves or hates? Is there an existing thing this must fit into?

Ask these only when the answer isn't obvious and would change what you build. Otherwise state your assumptions in the brief. Capture confirmed answers in the project notebook and working-style preferences in `memory.py`.

## Question budget by task size

| Task size | Max questions |
|---|---|
| One-line fix / clear edit | 0 |
| Small feature | 0–1 |
| Visual/UX change with taste at stake | 1 round of 2–3 options or a 2-demo comparison |
| New project / architecture / client deliverable | 1 round of 3–4, then proceed and state remaining assumptions |

## Confidence, asking and delegating

Do not ask because you feel unsure; ask because the **cost of guessing wrong** is high. Confidence here means: "would a reasonable expert agree on the default?"

- **Confident + low stakes** → decide, state the assumption in one line, build.
- **Not fully confident + high stakes** (taste, architecture, money, data, security, irreversible) → ask via the structured question tool. **Explain why each question matters in one line** and what changes with the answer: "Is this for paying customers? (changes auth, billing, and how strict we are about edge cases)". People answer better when they know why.
- **User is also unsure** → don't push them to guess. Research 2–3 possible options within the triage budgets (`research.md`), then explain each with the consequence format (`you get / cost / gives up`) and ask again — or, if research is unavailable, give your best 2 options with honest tradeoffs.
- **User says "you decide" / "do whatever you think is best"** → decide with your best judgment, write the rationale + assumptions in 2 lines, and proceed. Do not bounce the question back.
- **User ignores or skips a question** → proceed with the stated default and make it easy to change.
- Never pretend certainty you don't have: say "I'm assuming X" when you are assuming.
- Questions are for decisions that are the user's to make. Do not ask them to choose implementation details they hired you for.
