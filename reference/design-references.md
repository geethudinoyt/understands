# Design References — A Method, Not a Style Book

How to turn a visual brief or fuzzy word into design direction **by research**. This file intentionally contains no style templates and no example themes — pre-baked looks become crutches and stop you from designing for the specific brief.

## Universal baseline (applies to every style)

- **Palette roles, not a pile of colors.** One dominant surface, one secondary, 1–2 accents that mark actions/highlights only.
- **Type with intent.** A display voice + a readable text face; 4–6 step scale; deliberate weights.
- **Real icons.** A coherent SVG set or custom SVGs; never raw emoji as UI icons.
- **Hierarchy first.** One primary action per view; obvious levels (headline → body → label).
- **States are design.** Hover, focus, active, disabled, loading, empty, error — not just the happy path.
- **Motion with purpose.** One meaningful transition beats ten decorative ones; respect `prefers-reduced-motion`.
- **Accessibility is the floor:** contrast ≥ 4.5:1 body text, visible focus, labels, keyboard reach, semantic HTML, alt text.
- **Copy is part of the design.** Specific, short, human words; generic copy makes good layouts look automatic.

## Decoding words → research questions (not fixed looks)

A word like "colorful", "comic book", "clean", "premium" is a *clue*, not a spec. Use the NOT-column in `fuzzy-terms.md` to avoid literal misreads, then **research to ground the meaning in this brief**:

- Who is the audience and what do they trust/love in this category?
- What do category leaders do (conventions), and where is the opening to be different?
- Which qualities of the word matter here — rhythm? boldness? restraint? texture? motion? playfulness? density?

The final look must come from evidence about this brief + the user's words + saved preferences — not from a checklist and not from a favourite default.

## How to find references (method)

Do not guess a style from memory and do not start from a gallery you like. Run a short research pass (see `ui-craft.md` for rings and budgets):

1. **Search the qualities, not the vague word.** Turn the brief into 2–3 searchable themes (category + mood + medium) and query those.
2. **Useful source types** (open them; don't trust titles alone):
   - real products in the category — search `<category> websites <current year>`, `best <category> site`, `site:mobbin.com <category> <screen>`, `site:land-book.com <category>`, `site:lapa.ninja <category>`
   - showcases/portfolios — `site:dribbble.com "<theme>"`, `site:behance.net "<theme>" case study`, `site:awwwards.com <theme>`
   - live code — `"<effect/pattern>" codepen.io` or open-source component examples
   - design systems & platform docs for usability floor — Material 3, Apple HIG, Fluent, Carbon, Polaris, Atlassian, GOV.UK, WCAG, MDN/web.dev/caniuse
   - source libraries for fonts (Google Fonts, Fontshare — check licences), icons (Lucide, Phosphor, Tabler, Heroicons), colour/contrast tools
   - wildcards: editorial/print/game/film/packaging/museum work with a relevant quality
3. **Check dates and tone.** Recent where the brief is trend-sensitive; note the date you checked. Avoid undated content farms.
4. **Open the page and look.** Use vision/screenshot tools when available (desktop + mobile); otherwise inspect DOM/CSS (fonts, colours, spacing, structure). Save URLs you actually used.

## Extract qualities → invent directions

For each kept reference write: **what it does · why it works · the quality worth borrowing · what not to copy** (logos, copy, exact assets/layouts). Keep 5–7 references across at least three rings.

Then synthesize **2–3 directions for this brief** (cards in `ui-craft.md`), score each on: fit to audience/brief · clarity of the primary action · distinctiveness (not generic/AI-default) · feasibility (stack, time, devices, accessibility) · fit with the user's saved preferences. Pick the **2 best** (3 for big scope) that are genuinely different — differ on ≥4 of 6 axes: layout structure, type, palette roles, shape/elevation, imagery/texture, motion.

- If two options differ only in colours or fonts, they are not two options.
- If you catch yourself reaching for your default look, stop and re-derive from the board + brief + memory.
- No copying copyrighted assets, copy, logos or a full layout; borrow qualities and recombine.

## From directions to the user

Create the blank demo scaffold: `python scripts/demo.py "<headline>" --subtitle "<same copy>" --count 2` (or write your own small HTML files). Design each file as its direction — full HTML/CSS, same copy, different structure and feel. Ask via the structured question tool: **this / that / try again / something else**. "Try again" means a new research pass and a fresh round of directions, not a tweak of the rejected one.

When the chosen direction is built, follow the vision loop and verification in `ui-craft.md`. If the web/browser tools are unavailable, say so, use the brief + memory + the baseline above, still invent two distinct directions, and state what you assumed.

## Keeping it fresh

Trends and tooling change. Research the date-checked present when the brief depends on it; never present an old trend as current, and never let a past project's look dictate the next one.
