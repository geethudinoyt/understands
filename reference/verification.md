# Verification — Done Means Checked Against the Brief

"Done" is not "the code compiles" and not "the agent said it works". Done is **the stated output matches the brief, seen with a human's eyes or proven by a test.**

## Write the definition of done first

From the translated brief, state 2–5 checkable sentences:

- "The home page shows the new palette with a primary color, one secondary, two accents; no page is monochrome purple."
- "The installer works on a clean Windows machine without QEMU pre-installed."
- "Search returns results for the query and clicking one plays it."

If you cannot write those sentences, you have not translated the intent yet.

## What to check before saying done

### For anything you can run

- Run it from a clean state — not only the dev server already warm on your machine.
- Test the primary path the user asked for, **and one failure/empty state**.
- If it is a desktop/mobile app, test on a fresh environment (no hidden prerequisites) — like a user installing it on their friend's machine.
- Check the console/network logs for errors and silent warnings.

### For UI / visual work

- Look at the result (screenshot or preview) at desktop and mobile widths.
- Click every button and link you touched; check hover/focus/disabled states.
- Check empty, loading, error states.
- Contrast and keyboard basics: can you tab to it; is the text readable; do focus states exist.
- Compare against the decoded term: did you actually deliver "bold outlines + halftone", or something you quietly replaced with a gradient?

### For code changes (when reviewing an agent's or your own output)

- Prefer reading the **diff**, not the summary.
- Ask for the **risk map**: the few lines where a bug would hide (state changes, I/O, auth, data loss, concurrency) — then verify those lines yourself.
- Run tests/typecheck/lint if the repo has them.
- Never report "tested" if you only ran one happy path.

### For research-driven work

- Did the output actually include today's findings (e.g. current discoverability file, platform-specific requirement), and did you say when you checked?

## Report what you did NOT verify

End the work with a short honest note when relevant:

```
Verified: preview at 1280 and 390 widths, all buttons, empty state.
Not verified: real Safari on iOS, screen reader pass, load time on low-end Android.
```

Being explicit about unverified edges is better than silent overclaiming.

## The human-checkable summary (the diff you show the user)

After the build, show a compact "what changed vs what you asked" list — 3–6 bullets max:

- "Palette: replaced mono-purple with ink `#111`, paper `#FAF6EE`, accent red `#D7263D`, teal `#1B9AAA`."
- "Icons: switched emoji to Lucide SVGs."
- "Assumption: 'clear' = shorter copy on cards; rewrite copy if you wanted denser content."

This is what teaches the user the vocabulary and lets them catch a wrong assumption before it spreads.

## Acceptance-testing checklists

- Functional: does each requirement in the brief work?
- Visual/taste: does it read as the decoded term (not the literal one)?
- Accessibility: focus, contrast, labels, keyboard path.
- Security basics when user data or auth is involved: trust of input, secrets not in client, authorization checked server-side.
- Fit: does it run on the user's intended audience/device class?
