# Design References — Starting Points, Not Templates

Heuristics for decoding visual words into a concrete direction. Use these to pick defaults and to write demo variants. **Do not copy a named template; do not treat these as the only good choices.**

## Universal baseline

- **Palette roles, not a pile of colors.** One dominant surface (≈60%), one secondary (≈30%), 1–2 accents (≈10%). Accents mark actions and highlights only.
- **One display type + one text type.** Distinctive display face for headings, readable face for body; limited sizes (4–6 step scale); consistent weights.
- **Real icons.** A coherent SVG set or custom SVGs; never raw emoji as UI icons. (Open sets to consider: Lucide, Phosphor, Tabler, Heroicons — check current licenses.)
- **Hierarchy first.** One primary action per view, clear heading/body/label levels, obvious focus.
- **Motion with purpose.** One meaningful transition beats ten decorative ones; respect `prefers-reduced-motion`.
- **States are design.** Hover, focus, active, disabled, loading, empty, error — not just the happy path.
- **Accessibility is baseline:** WCAG-minded contrast (≥ 4.5:1 for body text), visible focus rings, labels, keyboard reachability, alt text. Accessibility is the floor of every style on this page.
- **Copy is part of the design.** Concrete, specific words beat generic placeholders; bad copy makes good layouts look "AI slop".

## Direction heuristics

### "Not AI slop" (the default recovery)

Signals of the generic default to avoid: purple/indigo gradient background, all-Inter typography, three equal feature cards with emoji icons, vague hero copy, everything centered, no distinctive color or type.

Fix: choose one strong direction (editorial, brutalist, retro-print, calm-neutral, illustrative, etc.), build a real 3-role palette, pair a display face with a text face, replace emoji with one SVG icon set, tighten copy, add one non-generic layout moment.

### "Colorful"

Multi-accent palette with roles; accent colors used on interactive elements, badges, charts, illustration; consistent contrast. Optional: one gradient/mesh as a *background* accent, not everywhere. **Not** rainbow flashing unless the user explicitly asks for flashing.

### "Comic book" / "comic style"

Thick ink outlines (2–4px black or near-black), flat saturated primaries/secondaries, halftone dot textures, hard offset shadows (no soft blur), speed lines/radiating bursts, speech-bubble or caption shapes for callouts, hand-lettered/comic display font (check license), high-energy layout. **Not** a grid of comic panels unless they asked for panels.

### "Premium"

Restrained palette (2–3 colors, often a warm neutral + one deep accent), generous whitespace, fine type with careful tracking, subtle depth/shadows, slow micro-motion, attention to detail in spacing. Not "gold + serif + black" automatically.

### "Clean" / "minimal"

Strong grid, whitespace, limited palette, fewer borders/shadows, excellent type hierarchy, clear states. Minimal is not empty; it is deliberate.

### "Retro" / "brutalist" / "glass"

- Retro: era-specific palette + type (check which era or reference the user means), grain/halftone, badges/shape motifs.
- Brutalist (web): raw layout, heavy borders, monospace or oversized display type, visible structure, harsh contrast.
- Glass: translucent layered surfaces, background blur, thin highlights — but keep text contrast readable and provide fallbacks.

### Playful / creative

Bold shapes, one or two saturated colors, a fun display face, bouncy micro-interactions, illustrated or die-cut illustration elements. Keep usability and contrast intact.

## How to use these in a demo

For a 2-demo comparison, use the **same copy and content** in both, and vary the direction clearly (e.g. "comic cover" vs "editorial minimal"). One screen is enough. Put a one-line label on each. Then ask with the structured question tool.

## How to find references (method, not a link list)

Do not guess what a style looks like and do not rely on your memory of a trend. Steal *qualities*, never layouts or copy. Run this loop:

1. **Translate the word into 3 searchable qualities first.** "Comic book" → `comic book style website`, `halftone bold ink landing page`; "premium" → `luxury fintech landing page`, `minimal serif premium website`; "modern dashboard" → `modern analytics dashboard ui`. Search the qualities, not the vague word.
2. **Search the sources that show real work, not SEO listicles.** Useful query shapes (whichever engine you have):
   - `"<style>" "<thing>" site:dribbble.com` — visual direction, UI shots
   - `site:behance.net "<style>" <thing>` — fuller case studies
   - `site:awwwards.com <style>` or `site:land-book.com <style>` or `site:lapa.ninja <style>` — landing-page references
   - `site:mobbin.com "<app type>" "<screen/pattern>"` — real product patterns (onboarding, pricing, tables)
   - `"<style>" "<thing>" codepen.io` — live CSS/JS effects
   - `"<style>" website <current year>` — recent takes; check dates
3. **Check primary design-system and platform docs for patterns and a quality floor:** Material 3, Apple Human Interface Guidelines, Fluent, Carbon, Atlassian, Polaris, GOV.UK Design System; W3C/WCAG for accessibility; MDN and web.dev for CSS capability; caniuse for support. These tell you what a *usable* pattern is, even when the user wants a wild style.
4. **Choose references that fit the decoded term and the user's context.** Screen 2–4 and keep 2 (one safer, one bolder). Reject anything off-tone, outdated, or from an undated content farm. Open the page; look at a screenshot or preview if you can (browser tool/screenshot, not just the title).
5. **Extract qualities into a direction card** (5 lines): palette roles · type pairing · shape/border/shadow language · layout rhythm · motion/energy. This is what you build from — not a copied image.
6. **For fonts, icons, and colors, go to the source libraries:** Google Fonts / Fontshare (check licenses), icon libraries (Lucide, Phosphor, Tabler, Heroicons — check current license), color tools (Coolors, Realtime Colors, contrast checkers). For accessibility checks use a contrast checker / WCAG guidance.
7. **When the user asks for "current/trending":** use the research method (`research.md`) — recent year, dated sources, two independent looks, and note the date you checked. Trends change; never present an old trend as current.

If the web/browser tools are unavailable, say so and build from the heuristics on this page, naming what you assumed.

## From reference to two demos

- Pick **two** directions that are clearly different (e.g. "comic cover" vs "manga ink"; "editorial warm" vs "neo-brutalist"), both plausible for the brief.
- Use the **same copy and content** in both so the comparison is about style.
- Keep each demo small (one self-contained HTML file each, same content). Label them in one line.
- Ask via the structured question tool: "this / that / something else — paste a reference".
- Apply the chosen direction **consistently** (tokens for palette/type/spacing/borders) and keep accessibility as the floor: contrast, focus states, keyboard reachability, readable body text.

## Keeping it fresh

Visual trends and tooling change. Treat this file as heuristics for *decoding*, not as a catalogue of what is currently fashionable — if the user asks for "current/trending design", research it.
