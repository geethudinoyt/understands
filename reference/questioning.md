# Questioning, Confidence, Demos & Forks

Ask when the wrong guess is expensive. Everything else is a stated default. Never interrogate for low-stakes choices, never bury a decision in prose.

## Cost test

**Cost of a wrong guess ≈ (chance the default is wrong) × (cost to redo it).** Low × low → default + one-line assumption. High × expensive → ask/show before building. High-stakes: visual identity/taste, public UX, architecture/stack, data model, security, money, deletion, client deliverables.

## Structured question tool

Use the host's multiple-choice question tool (OpenCode/Claude Code/Antigravity…) whenever asking.

- One round, **≤ 4 questions**, batched; respect the plan's `questions`.
- Each has concrete options + an "other / something else" escape hatch.
- **Explain why each question matters** in one line and what changes with the answer.
- Labels describe outcomes/directions (invented name + one line), not "variant B" or a colour name.
- Never ask what the repo, web, memory or notebook answers.
- User ignores/skips → proceed with the stated default, easy to change.

## Understanding check (before high-stakes work)

Show a 3-line restatement — what I think you want / constraints / what done looks like — and ask: *Yes, go ahead* · *Something's off — correct me*. Catches misreads before tokens are spent. Not a replacement for demos when taste is in scope.

## Confidence & delegating

- Confident + low stakes → decide, state assumption, continue.
- Not fully sure + high stakes → ask (or show options). High-stakes taste → research + 2–3 genuinely different direction demos (`ui-craft.md`), then ask: **this / that / try again / something else** and wait.
- **User also unsure** → research 2–3 options within budget, explain each consequence, ask again.
- **"You decide"** → decide with best judgment, write rationale + assumptions, proceed — don't bounce it back.
- Never fake certainty. "I'm assuming X" is fine.

## Architecture ambiguity → consequences, then fork

```
Option A — <name>: You get … / Cost … / Gives up …
Option B — <name>: You get … / Cost … / Gives up …
My recommendation: A, because <tied to constraints/audience>.
```

Then ask "A, B, or something else?" (question tool). If a cheap prototype would teach you something, do that first and say what it showed.

## Discovery gaps (ask only the missing ones)

Audience & outcome · **anti-goals** ("not another X") · references loved/hated · constraints/budget/timeline · success metric · devices/platform. Infer from repo/files/notebook first; state assumptions in the brief; record confirmed answers in the notebook and working-style preferences in memory.
