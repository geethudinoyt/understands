# UI Craft — Think, Research, See, Then Build

Use this whenever the task builds or changes **any user-facing surface** — website, landing page, dashboard, web/mobile app, editor, game UI, portfolio, storefront, email, docs — **even if the user never mentions design**. Good UI is not decoration; it is how the product is understood.

Triage sets `ui_plan=yes` when the request both builds something and targets a UI. Follow the pass below; keep it timeboxed and cheap (budget: `ui_search_budget`, default 2 searches).

## 1. Think before building (short fixed pass, not endless)

Write these five lines (in the brief):

1. **Product category** — what this is, for whom (e.g. "online video editor for solo creators").
2. **Primary job of the screen** — the one action that must be obvious.
3. **Scope** — the 1–3 screens/states in play (and what is out of scope).
4. **Constraints** — existing site/brand/stack, device class, language, accessibility floor.
5. **Definition of done** — e.g. "creator can find import → cut → export; works at 390px; no AI-slop tells; focus states visible".

Then a **direction card** (5 bullets) before writing code: palette roles · type pairing · layout rhythm · shape/elevation · motion + one signature moment. Build tokens/variables once; reuse them.

## 2. Research the category, not just "design inspiration"

Real products in the same category are your best reference. Search with the constraint, then **open** 2–3 real sites/apps:

- `<category> websites <current year>`, `best <category> site`, `<category> app UI`
- `site:dribbble.com <category>`, `site:behance.net <category>`, `site:mobbin.com <category> <screen>`, `site:land-book.com <category>`, `site:lapa.ninja <category>`
- Platform/design-system docs for the usability floor: Material 3, Apple HIG, Fluent, Carbon, Polaris, Atlassian, GOV.UK, WCAG, MDN/web.dev/caniuse.

Extract **patterns, not pixels**:

- How do they structure the primary workflow (canvas + timeline, feed + composer, pricing + checkout, onboarding)?
- Navigation and information hierarchy: what is always visible vs hidden?
- Visual language: what makes the category feel trustworthy/creative/fast? Common conventions users already expect vs the one differentiator worth copying as a *quality*.
- States people forget: loading, empty, error, success, offline, permission-denied.

Write down: "Adopt: … (convention). Differentiate: … (one quality). Avoid: … (generic/AI-slop tell)." Never copy logos, copy, or copyrighted assets. If web/browser tools are unavailable, use the heuristics in `design-references.md` and say so.

## 3. AI-slop audit (before and after building)

Generic AI-looking UI has recognizable tells. Not every one is a sin — judge against the brief and whether the design has a point of view:

- One purple/indigo hue or dark neon glow everywhere; gradients on everything.
- Default Inter/Roboto only, no type contrast; all text the same weight.
- Emoji as icons; three equal rounded feature cards; everything centered.
- Vague marketing copy ("Elevate your workflow"); stock abstract 3D blobs; random glassmorphism.
- Same spacing/rhythm in every section; no focal point; no real states; unreadable contrast.

If any of these appear **without a reason**, fix the system: 3-role palette + 1–2 accents, distinct display + text type, a real icon set or custom SVGs, hierarchy with one primary action per view, concrete copy, varied layout rhythm, accessible contrast/focus/keyboard, designed states.

## 4. Vision loop (use it when the model/tools can see images)

If your model has vision and you have screenshot/browser tools:

1. Screenshot **2 references** and your own build at desktop (~1440) and mobile (~390).
2. Look at the screenshot with vision and critique against the direction card: hierarchy, spacing, alignment, contrast, slop tells, mobile breakage, "would a creator trust this?".
3. Fix the top 3 issues; screenshot again. **Max 2 passes** — don't loop forever.
4. Report the 2–3 fixes in one line each.

If vision is unavailable: inspect the DOM/CSS (computed palette, fonts, contrast, widths), run automated checks (overflow, console errors, links), and apply the rubric from this file by reading the code. Say which mode you used.

## 5. Build with a system, not one-off styles

- Tokens first (palette, type scale, spacing, radius, shadows); components consume tokens.
- One primary action per view; clear hierarchy (headline → body → label).
- Real states: hover, focus, active, disabled, loading, empty, error.
- Responsive breakpoints at 360/390/768/1024/1440; no horizontal scroll.
- Motion with purpose, respecting `prefers-reduced-motion`.
- Accessibility as floor: contrast ≥ 4.5:1 body text, visible focus rings, labels, keyboard reach, semantic HTML, alt text.
- Copy is UI: specific, human, short.

## 6. Verify UI like a user

Click every button/link you touched; check hover/focus/disabled; check empty/loading/error; check 360/390/768/1024/1440; check keyboard and contrast; check console/network errors; compare against the direction card and the AI-slop list. Report **verified / not verified** — e.g. "verified Chrome desktop/mobile emulation; not verified real Safari/iOS, screen reader, High Contrast mode".

## 7. Combine with the user's memory

If memory has working-style entries for this user (e.g. "prefers two demo options before building", "wants explainable tradeoffs", "dislikes purple gradients"), apply them. Confirmed preferences beat generic heuristics; note which preference you used. If a new visual meaning is confirmed or corrected, save only that meaning (never the prompt) via `memory.py`.
