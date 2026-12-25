# Contributing

Thanks for helping make agents understand humans better.

## Ways to contribute

- **Add a fuzzy term.** Edit `reference/fuzzy-terms.md`: what it usually means, what it does NOT mean, the default you would pick if stakes are low, and when to ask instead. Include a real example.
- **Add an example.** Drop a short markdown file in `examples/`: user's words → decoded meaning → what was built → what was saved to memory.
- **Improve a reference.** Sharpen questioning, research, verification, or memory guidance with something you learned from a real session.
- **Fix the memory CLI.** Keep it Python 3.8+, stdlib only.

## Rules

1. Keep `SKILL.md` short. Detail belongs in `reference/`. If `SKILL.md` grows past ~250 lines, move something out.
2. Never hardcode time-sensitive facts as permanent truth (specific SEO checklists, framework versions, platform limits). Put them in `reference/research.md` as *examples of what to verify*.
3. Preserve the core promise: **no interrogation, no silent guessing on high-stakes choices, no learning from guesses.**
4. Test prompt changes against at least two agents if you can, and note which ones in the PR.
5. If you write with an AI agent, say so in the PR and make sure you reviewed and tested the result yourself.
6. By contributing you agree your work is licensed under MIT.
