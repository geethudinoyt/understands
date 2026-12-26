# /tellme — Tell Me the Project (or a Topic) Simply

Triggered by the `/tellme` command. Goal: make the user actually understand the project, the design, and the research — in simple words, in their language mix.

## Inputs
- Topic/question from the command arguments (may be empty).
- `.understands/project.md` (project notebook: goal, direction, tokens, decisions, research ledger, open questions, verified/not verified).
- If no notebook: say so plainly, then explain from the repo (README, docs, key files).

## If the topic is empty — explain the whole project
1. **What it is, who it's for, what problem it solves** — 2–3 lines, no jargon.
2. **What has been built and how it works** — step by step in plain language; how a user would use it; no code dumps.
3. **Design direction and why** — palette roles, type pairing, signature element/motion, product form — in human terms.
4. **What research found and how it changed decisions** — 2–4 bullets: *what we learned → source + date → what we did differently*.
5. **How to run/use it, key decisions, open questions, verified / not verified.**
6. **Tiny glossary** — each technical word that appeared, explained in one plain line.

## If the topic is given — explain just that
Feature, decision, research finding, design choice, file, or error:
- What it is → why it matters here → what we chose and why → alternatives and trade-offs → source + date if it came from research.
- If the user replies "tell me more" about one point, go deeper on that point only.

## Style
- Short, warm, concrete: headings + bullets, short sentences.
- User's language mix; no jargon without a gloss.
- No code dumps, no unverifiable guesses; if something isn't in the notebook and you can't check it, say so.
