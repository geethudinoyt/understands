---
description: Tell me about this project or a topic in simple words (from the project notebook + research)
---
Tell the user simply, in their language mix, using the `understands` skill if available.

Topic / question (may be empty): $ARGUMENTS

1. Read `.understands/project.md` in the current project if it exists. Also check README/docs and memory (`scripts/memory.py profile`) if useful. If there is no notebook, say so plainly and explain from the repo.
2. **If the topic is empty → explain the WHOLE project in simple words:**
   - What it is, who it's for, what problem it solves (2–3 lines).
   - What has been built and how it works — step by step in plain language, no code dumps.
   - The chosen design direction and why (palette roles, type pairing, signature element/motion — in human terms).
   - What research found and how it changed decisions: 2–4 bullets of `what we learned → source + date → what we did differently`.
   - How to run/use it, key decisions, open questions, and what is verified vs not verified.
   - A tiny glossary: each technical word used, explained in one plain line.
3. **If the topic is given → explain just that** (a feature, a decision, a piece of research, a design choice, a file, an error): what it is → why it matters here → what we chose and why → alternatives and trade-offs → source + date if it came from research.
4. Keep it short, warm and concrete: headings + bullets, short sentences, no jargon without a gloss, no unverifiable guesses. If something isn't in the notebook and you can't check it, say so.
5. If the user replies "explain more" about one point, go deeper on that point only.
