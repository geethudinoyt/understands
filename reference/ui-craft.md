# UI Craft — Research the Product, Learn the Principles, Invent the Design

Use this whenever the task builds or changes **any user-facing surface** — website, landing page, dashboard, web/mobile app, editor, game UI, portfolio, storefront, email, docs — **even if the user never mentions design**. Triage sets `ui_plan=yes` when the request builds something with a UI target.

**No style templates and no example themes live in this skill, on purpose.** Fixed looks go stale and become crutches. You are the designer: research the product, its users, current craft and references for **this** brief, invent genuinely different directions, show the best ones, let the user choose, then build and verify. Budget: `ui_search_budget` searches (default 4); 2–3 demos.

**TL;DR — apply these; the sections below are detail on demand:**

1. **Product form first:** *marketing page / content site* vs *app or tool screen* (editor, dashboard, IDE, game HUD). Tools are built as a working app shell (toolbar, panels, work area, bottom panel) — never a hero-and-sections landing page. Choose the matching demo kind (`--kind app` or `--kind page`).
2. **Research the product & features** (table stakes / differentiators / traps; keep·adapt·drop; 1–2 original ideas) and write an **interaction map** — every must-have control and flow.
3. **Design principles + 5–7 references + component behaviour** (3 rings), reference board, 2–3 direction cards, pick the best 2, AI-slop + logo-swap + surface-rule audits.
4. **Show 2–3 designed demos and wait for the user to pick** (this / that / try again / something else). Do not build the full product before a choice.
5. **Parallel roles** when the host supports subagents (`orchestration.md`): research roles → build → review/QA roles; one writer per file; lead integrates; max 2 review rounds.
6. **Interaction completeness:** every control actually works — no dead buttons, real state changes, save/undo/feedback, panels open/close without breaking layout or blurring content, keyboard/focus sane, states handled.
7. **Signature:** one original SVG/illustration asset + one purposeful motion moment + one line on what makes it ours.
8. **Red-team + vision loop + honest report** (verified / not verified, research notes, notebook updated, retro question).

## 1. Think before building (short, fixed pass)

Write five lines in the brief:

1. **Product category** — what this is, for whom, what their core job-to-be-done is.
2. **Product form** — choose one: **marketing page / content site** (visitors read and decide) or **app / tool screen** (users do work inside: editor, dashboard, IDE, game HUD, admin console). This decides the primary screen. For an app/tool, the main screen is a working shell — toolbar, panels, the work area (canvas/table/feed), bottom panel — with the work area dominating; a hero + stacked sections page is the wrong answer for a tool. State the form in the brief and use the matching demo scaffold (`--kind page` or `--kind app`).
3. **Primary job of the screen** — the one action that must be obvious.
4. **Scope** — the 1–3 screens/states in play; what is out of scope.
5. **Constraints** — existing brand/stack, platform, device class, language, accessibility floor, saved preferences (`memory.py profile`).
6. **Definition of done** — e.g. "creator can find import → cut → export; 390px works; focus visible; no generic-AI tells; no cluttered chrome; every control in the main flow works".

## 2. Research the product & features before pixels

- **What is this category?** Search `<category> explained`, `<category> UX patterns <year>`, `<category> app teardown`, `<category> usability`, `best <category> site <year>`, app-store listings, G2/reviews/Reddit complaints, open-source alternatives. Learn users' vocabulary, must-have flows, common failures.
- **Feature landscape:** list **table stakes** (users expect), **differentiators** (what earns love), **traps** (fashionable features that don't serve this job). For each feature the user asked for, decide: keep · adapt · drop (with one-line reason tied to the core job). Never copy a famous product's feature set wholesale — a campus-problems app does not need Stories just because Instagram has them. Propose 1–2 **original feature/interaction ideas** grounded in this brief; present them as suggestions, not surprises.
- **Flows before screens:** define the primary flow and the states (empty, loading, error, success, permission) before drawing components.
- **Interaction map (feature completeness):** from the table-stakes list + the user's requested features, write the must-have **controls and behaviours** for the primary screen (e.g. for an editor: import/add media, select clip, edit its properties, split/trim, delete, undo/redo, save indicator, aspect-ratio switch, playback, settings/inspector panel, export action, keyboard shortcuts). Every item on this map must be **actually wired** — no dead buttons, no decorative-only controls, no placeholder "coming soon" links in the primary flow. State persists across interactions (in-memory/localStorage) so the screen behaves like a product, not a screenshot. Build this vertical slice **completely** before adding nice-to-haves.
- **Current tech stack:** if the stack is open, research current options against the constraints (official docs, release notes, compatibility, bundle/perf, a11y, maintenance, licence). Pick the simplest stack that fits the brief; explain trade-offs; do not chase trends. See `research.md` for method.

## 3. Learn design principles, not recipes

Before inventing, refresh the fundamentals from current authoritative sources (not from memory): visual hierarchy, contrast, proximity, alignment, repetition/consistency, balance, whitespace, affordance, feedback, Fitts/Hick laws, Gestalt grouping, progressive disclosure, accessibility (WCAG), and how they apply to **this** platform. Query like `<principle> web design <year>`, `site:nngroup.com <topic>`, `interaction design foundation <topic>`, official design-system guidelines (Material 3, Apple HIG, Fluent, Carbon, Polaris, GOV.UK), `web.dev <topic>`, `MDN <feature>`. Read one or two teardown/case studies of good products in this space and note **which principle** they use. Apply the principle; do not copy the surface.

## 4. Reference research — gather, look, extract (within budget)

Use the three rings from `design-references.md`; aim for **5–7 references from at least three rings** and open them (browser/screenshot → vision if available; otherwise DOM/CSS inspection):

- **Category leaders** — what users already expect (workflow, navigation, density, trust signals).
- **Adjacent best-in-class** — same job/audience in another category; borrow rhythms and solutions.
- **Wildcards** — editorial/print/game/film/packaging/illustration/type/motion work that has a quality worth recombining.

**Component-level research:** when a specific feature is in scope (a like button, a composer, a timeline clip, a filter bar, a checkout), research **that component** across real products: search `<component> UI pattern <year>`, `site:mobbin.com <component>`, `site:pageflows.com <flow>`, design-system docs, `site:dribbble.com <component>`, `codepen.io <component>`. Study how it looks, what feedback it gives, how it animates, and its states. Then extract behaviour qualities and **redesign** it for this product's context — never paste a copy.

For each kept reference write a board row: **what it does · why it works · the quality to borrow · what not to copy**. Extract principles and qualities, never logos, copy, images or exact layouts. Where to find continuously updated references, theory, colour/type/SVG/motion resources: `design-references.md`.

## 5. Invent 2–3 candidate directions — then pick the best two

Synthesize direction cards from the board + product research + saved preferences:

```
Name: <invented short name>
Idea: <one sentence point of view>
Audience fit: <why this suits the brief, users, platform>
Palette roles: <dominant / secondary / accent(s) with jobs>
Type: <display voice + text face pairing>
Layout & rhythm: <structure that fits the flow - not the wireframe default>
Shape, border, elevation: <geometry, texture, shadow logic>
Imagery / illustration / iconography: <what original art or system>
Motion / signature: <one memorable interaction moment>
Borrowed from: <refs + which qualities>
Risk: <what it gives up>
```

Rules:

- Consider **3 directions, pick the 2 best-fitting** (3 for big scope) for the brief/audience/memory — not favourites, not the first idea.
- Final options must differ on **≥4 of 6 axes**: layout structure · type pairing · palette roles · shape/elevation · imagery/texture · motion. **Colour/font swaps are not two options.**
- **Logo-swap test:** if you replaced the logo and name, could someone mistake your design for a known product or a generic template? If yes, push the concept further (original layout idea, SVG art system, copy voice, interaction signature).
- **Signature deliverables — required, not plans:** every direction must define and ship (a) one **original visual asset** made for this product — an SVG icon family / illustration / motif / custom component grounded in `visual-craft.md` — and (b) one **purposeful motion moment** (keyframes/easing, state feedback, reduced-motion fallback). Do not leave these as intentions; build them and verify them.
- Do not reuse a look you used in another task by reflex. No preset shelf.
- **Surface-type rule (utility vs expression):** for marketing/brand/editorial/portfolio pages, visual expression can lead. For **tools** — editors, dashboards, IDEs, data apps, game HUDs — utility leads: keep a neutral/dark work surface when media/colour accuracy matters, let the primary work area (canvas/timeline/editor) dominate the viewport, keep chrome compact, and put identity into typography, accent roles, original icons/SVG, copy and one signature micro-interaction. Never shrink the work area to make room for decorative cards. Research what the category expects; any deviation must earn its place.

## 6. AI-slop audit (before and after building)

Generic AI-looking UI has tells — judge against the brief and point of view:

- one purple/indigo hue or dark neon glow everywhere; gradients on everything;
- one default font at one weight; emoji as icons; three equal rounded cards; everything centered;
- vague marketing copy; stock 3D blobs; random glassmorphism;
- identical rhythm in every section; no focal point; no real states; weak contrast.

If they show up without reason, fix the system: palette roles, type contrast, real icon set or custom SVGs, hierarchy with one primary action, concrete copy, rhythm, accessibility, designed states.

## 7. Show the options — the choice is the user's

```bash
# app/tool screen (editor, dashboard, IDE): app-shell wireframe
python scripts/demo.py "<headline>" --subtitle "<same copy>" --kind app --count 2

# marketing / content site: page wireframe
python scripts/demo.py "<headline>" --subtitle "<same copy>" --kind page --count 2
```

Creates blank, unstyled `demo-a.html`, `demo-b.html` with the **same copy** (no theme baked in). `--kind app` is an empty app-shell skeleton (toolbar / left panel / work area / right panel / bottom panel); `--kind page` is a generic content-page wireframe. Pick the kind that matches the **product form**; replace the skeleton with the product's real primary screen. Design each file fully as its direction card — HTML, CSS, layout, SVG, motion. Keep the copy identical across demos. Never ship the wireframe unstyled. **Stop and wait for the user's choice before building the full product** — the demos are the preview.

Ask via the structured question tool:

- **Option A — <invented name>:** one line (structure + type voice + palette roles + signature).
- **Option B — <invented name>:** one line.
- **Try again:** fresh research pass + a new round of invented directions (not a tweak of the rejected one).
- **Something else:** describe it or paste a reference.

## 8. Build the chosen direction with a system and real craft

- Tokens first (palette, type scale, spacing, radius, shadow, motion); components consume tokens; reuse.
- **Craft how-to lives in `visual-craft.md`**: colour theory & palette construction, typography pairing, layout/spacing, original SVG art & icons, keyframes/motion, imagery/texture, performance and accessibility. Research current guidance for each; the file tells you how to learn and apply, not a fixed recipe.
- Real states: hover, focus, active, disabled, loading, empty, error. Responsive 360/390/768/1024/1440, no horizontal scroll. Motion with purpose, `prefers-reduced-motion`. Accessibility floor: contrast, labels, keyboard, semantics, alt text. Copy is UI.
- **Interaction completeness — test it like a user, not like a viewer:** wire every control on the interaction map; clicking must change state or navigate; save/undo/feedback animations actually run; settings/inspector panels open and close cleanly; opening a panel/overlay must not accidentally blur, block or shift the rest of the UI (intentional modality only, with focus management and Escape to close); keyboard shortcuts work or aren't advertised; empty/error states exist; state persists while using the app. No dead links/buttons, no fake controls, no "coming soon" in the main flow.
- **Use the tools you have** (browser, screenshot, vision, code/DOM inspection, free MCPs/skills after user consent — `capability-research.md`) to observe the real rendered result and improve it.
- **Parallel roles (`orchestration.md`):** for medium/large builds, run research roles in parallel (category/features, visual references, principles/patterns, type/colour, UX/flow, motion, tech, a11y), then build (one writer per file; or lead builds), then review roles in parallel (design critic, **UX/functionality tester**, red-team/bug hunter, a11y, performance, coherence verifier) and let the lead/fixer apply blockers + majors. If the host has no subagents, run the same roles as sequential passes — still do the click-through QA. Max 2 review rounds; unresolved issues go in "known issues / not verified".

## 9. Vision loop (when the model/tools can see images)

Screenshot references and your build at desktop (~1440) and mobile (~390); critique with vision against the direction card (hierarchy, spacing, alignment, contrast, slop tells, mobile breakage, trust); fix the top 3; screenshot again; **max 2 passes**; report the fixes. Without vision: inspect DOM/CSS (computed palette, fonts, contrast, widths) and run automated checks; say which mode you used.

## 10. Verify and report

**Functionality QA first:** click/operate *every* control on the primary screen — buttons, inputs, toggles, sliders, tabs, panel open/close, format switches, save/undo, shortcuts; check that state changes and persists, feedback animations fire, no control is dead, opening panels/overlays does not blur or break the layout unintentionally (and Escape closes / focus returns). Then: hover/focus/disabled; empty/loading/error; 360/390/768/1024/1440; keyboard + contrast; console/network clean; compare against the direction card and AI-slop list. Run the red-team pass (`SKILL.md` step 9): what would the user reject, what looks generic, what breaks, what was claimed without checking — fix the top 3, then re-test the affected interactions. Report **verified / not verified** honestly, plus: **research notes (what I learned → source + date → how it changed a decision)**, references used, directions considered, why the chosen one fits, the signature asset + motion and one line on **what makes this ours, not a clone**, assumptions, and the questions you asked (with why). Update the project notebook (`.understands/project.md`: direction, tokens, decisions, research ledger, open questions; ≤ ~2 KB). Save a meaning/preference only after correction/confirmation (`memory.py`), then ask the one-question mini retro.
