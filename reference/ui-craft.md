# UI Craft — Research Widely, Invent the Directions, Then Build

Use this whenever the task builds or changes **any user-facing surface** — website, landing page, dashboard, web/mobile app, editor, game UI, portfolio, storefront, email, docs — **even if the user never mentions design**. Triage sets `ui_plan=yes` when the request builds something with a UI target.

**This file has no style templates and no example themes on purpose.** Pre-baked looks become crutches. You are the designer: study real references for this brief, invent several genuinely different directions, keep the best ones, show them, and let the user pick.

Budget: `ui_search_budget` searches (default 3), 2–3 demo files. Keep it tight but do the work.

## 1. Think before building (short fixed pass)

Write five lines in the brief:

1. **Product category** — what this is, for whom (e.g. "online video editor for solo creators").
2. **Primary job of the screen** — the one action that must be obvious.
3. **Scope** — the 1–3 screens/states in play, and what is out of scope.
4. **Constraints** — existing site/brand/stack, device class, language, accessibility floor, user preferences from `memory.py profile`.
5. **Definition of done** — e.g. "creator can find import → cut → export; works at 390px; focus states visible; no generic-AI tells".

## 2. Research the brief — build a reference board (use `ui_search_budget`)

Don't start from what you already like. Start from evidence about **this** product. Aim for **5–7 references from at least three different rings**; open them (fetch/browser/screenshot — not just snippets) and write a small reference board.

- **Ring 1 — category leaders / direct competitors.** Search: `<category> websites <current year>`, `best <category> site`, `<category> app UI`, `site:mobbin.com <category> <screen>`, `site:land-book.com <category>`, `site:lapa.ninja <category>`. These show what users of this category already expect (workflow patterns, navigation, what "good" looks like).
- **Ring 2 — adjacent best-in-class.** Products in a neighboring category with the same job-to-be-done or the same audience (e.g. a focused editor, a creation tool, a marketplace). Search `<adjacent category> UI <aspect>`, `site:dribbble.com <aspect> <category>`, `site:behance.net <category> case study`.
- **Ring 3 — wildcard / unexpected.** Editorial, print, game HUD, poster, museum, film, physical packaging, an award archive (`site:awwwards.com <mood>`, `site:thefwa.com <category>`), typography/colour/illustration sources. This is where a distinct point of view comes from — borrow a *quality*, not a layout.
- **Usability floor sources:** Material 3, Apple HIG, Fluent, Carbon, Polaris, Atlassian, GOV.UK, WCAG, MDN/web.dev/caniuse — for conventions and accessibility, not for style.
- **Look at images, not only text.** If vision/screenshot tools exist, screenshot and actually look at references at desktop and mobile. If not, inspect DOM/CSS (fonts, colours, spacing, structure) via the browser/HTML.

For each reference note: **what it does** · **why it works for that audience** · **the quality worth borrowing** (rhythm? type contrast? illustration? restraint? density? motion?) · **what NOT to copy** (logos, copy, exact layouts/assets). Write the board in 6–10 lines, not an essay.

## 3. Invent 2–3 candidate directions — for this brief, not from a shelf

From the board, synthesize directions that are genuinely different. For each candidate write a **direction card**:

```
Name: <short evocative name you invent>
Idea: <one sentence - the point of view>
Audience fit: <why this suits the brief/audience/preference>
Palette roles: <dominant / secondary / accent(s) with jobs>
Type: <display voice + text face pairing>
Layout & rhythm: <how the page/screen is structured - not the wireframe default>
Shape, border, elevation: <geometry, texture, shadow logic>
Motion / signature: <one memorable moment>
Borrowed from: <which references, which qualities>
Risk: <what could go wrong / what it gives up>
```

Hard rules for creativity and real choice:

- **At least 3 directions considered, then pick the 2 best-fitting** (3 if the scope is big) — chosen because they fit the brief, audience, platform and saved preferences, **not because they are your favorite or most familiar**.
- The final options must differ on **at least 4 of 6 axes**: layout structure · type pairing · palette roles · shape/elevation · imagery/illustration/texture · motion.
- **If two options differ only in colours or fonts, they are not two options — redo one.**
- Do not reuse a palette/type/layout you used in another task by reflex. If you notice a default creeping in (same fonts, same dark-neon look, same purple, same three cards, same generic serif+cream), stop and derive again from the board + brief + user memory.
- No preset shelf, no theme gallery in this skill. The names and looks are yours to invent.

## 4. AI-slop audit (before and after building)

Generic AI-looking UI has tells — judge against the brief and whether the page has a point of view, not by a checklist of banned things:

- one purple/indigo hue or dark neon glow everywhere; gradients on everything;
- one default font at one weight; emoji as icons; three equal rounded cards; everything centered;
- vague marketing copy; stock abstract 3D blobs; random glassmorphism;
- identical rhythm in every section; no focal point; no real states; weak contrast.

If they show up without a reason, fix the *system*: palette with roles, type with personality and contrast, a real icon set or custom SVGs, hierarchy with one primary action per view, concrete human copy, varied rhythm, accessible contrast/focus/keyboard, designed states.

## 5. Show the options — the choice is the user's

Use the blank scaffold (no theme baked in):

```bash
python scripts/demo.py "<headline>" --subtitle "<same copy>" --count 2
```

It creates `demo-a.html`, `demo-b.html` with the **same copy** and only a minimal unstyled wireframe. Now *design* each file as its direction card: write the HTML/CSS, structure and all. Same copy in every demo; different direction on the axes above.

Then ask via the structured question tool:

- **Option A — <invented name>:** one line of what it is (layout + type + palette role + signature).
- **Option B — <invented name>:** one line.
- **Try again:** "none of these — show me another round." (If chosen: do a **fresh research pass** and invent a new round of directions; don't tweak the rejected one.)
- **Something else:** "describe it or paste a reference."

Never ship the wireframe unstyled. Never present two near-identical demos.

## 6. Build the chosen direction with a system

Tokens first (palette, type scale, spacing, radius, shadows, motion), components consume tokens. One primary action per view; clear hierarchy. Real states: hover, focus, active, disabled, loading, empty, error. Breakpoints 360/390/768/1024/1440; no horizontal scroll. Motion with purpose, respecting `prefers-reduced-motion`. Accessibility floor: contrast ≥ 4.5:1 body text, visible focus rings, labels, keyboard reach, semantic HTML, alt text. Copy is UI: short, specific, human.

## 7. Vision loop (when the model/tools can see images)

1. Screenshot references and your own build at desktop (~1440) and mobile (~390).
2. Look with vision; critique against the chosen direction card: hierarchy, spacing, alignment, contrast, slop tells, mobile breakage, "would the audience trust this?".
3. Fix the top 3 issues; screenshot again. **Max 2 passes.**
4. Report the fixes in 2–3 lines.

Without vision: inspect the DOM/CSS (computed palette, fonts, contrast, widths), run automated checks (overflow, console errors, links), apply the rubric by reading the code. Say which mode you used.

## 8. Verify like a user, report honestly

Click every button/link you touched; hover/focus/disabled; empty/loading/error; 360/390/768/1024/1440; keyboard and contrast; console/network clean; compare against the direction card and AI-slop list. Report **verified / not verified** (e.g. "Chrome desktop/mobile emulation verified; real Safari, screen reader, High Contrast mode not verified").

In the final report say: the references you used, the directions you considered, why the chosen one fits, and the assumptions you made. Apply confirmed user preferences from memory and note which; save a new meaning/preference only after correction/confirmation (`memory.py`).
