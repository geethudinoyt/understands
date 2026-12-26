# Visual Craft — How to Learn and Apply It Fresh Every Time

No fixed palettes, recipes or style names here. Everything below is **how to research and apply** current craft for the brief. Look up the present guidance when you need it (official docs, standards, practitioner sources), then decide for this product.

**TL;DR:** palettes are role-based and contrast-checked; type is a display voice + text face on a small scale; layout uses tokens and lets the work area lead; SVG is original, minimal, token-themed and accessible; motion is purposeful with easing/keyframes and a reduced-motion fallback; every craft choice is verified at real sizes with the state/QA checklist. Read the section you need for the how-to; don't recite it.

## Colour — theory → palette roles → contrast

**Learn/refresh:** colour harmony (complementary, analogous, triadic, split-complementary, monochromatic), temperature and value, 60-30-10 proportion, simultaneous contrast, colour meaning/cultural associations, light vs dark surfaces, semantic colours (success/warning/error/info), gradient discipline.

**Where to look:** colour-theory articles from design schools/practitioners; official design-system colour docs; contrast/WCAG guidelines; colour-scale generators and palette tools; in-browser contrast checkers; colour science resources on perceptual colour spaces (OKLCH/CIELAB) if the stack supports them. Search `<topic> <year>`, `site:web.dev colour contrast`, `site:w3.org WCAG contrast`, `site:m3.material.io color`.

**Apply:**
- Define **palette roles** first (dominant surface, secondary surface, ink/text, muted text, primary action, accent(s), semantic states) and wire them into tokens; components use roles, never raw hex scattered around.
- Build tints/shades/state variants from the base colours; check every foreground/background pair against WCAG contrast (body ≥ 4.5:1; large text ≥ 3:1; UI boundaries 3:1). Never use colour alone to carry meaning.
- Accents mark actions/highlights; keep them scarce. Judge palettes in context (the whole screen at real size). For tools with media, keep the work surface neutral enough that media colours read true.
- Avoid generic defaults (one hue everywhere, rainbow overload, gradients on every surface) unless research shows it is the right call.

## Typography — voice + readability

**Learn/refresh:** type classification and pairing (contrast of structure not just style), type scales, line-height/measure, tracking at sizes, weights, numerals/OpenType features, variable fonts, fallback stacks, licensing (Google Fonts/Fontshare/self-hosted; check each licence).

**Where to look:** font libraries and pairing resources, type foundries, `fonts in use`-style showcases, design-system type docs, web typography articles/specs; query `<pairing/scale topic> <year>`, `site:fonts.google.com <mood>`, `site:fontshare.com <mood>`, `web typography scale <year>`.

**Apply:** choose a display voice + text face that match the direction; set a 4–6 step scale with consistent line-heights; limit weights; test at real sizes including 390px; verify contrast and legibility over textures/gradients; body copy never in a display face.

## Layout, grid, spacing, hierarchy

**Learn/refresh:** grid systems (12/8/4 columns, baseline), spacing scales, proximity, alignment, repetition, whitespace, F-pattern/Z-pattern scanning, progressive disclosure, visual weight, responsive breakpoints, container queries, safe areas.

**Where to look:** official layout docs (MDN CSS Grid/Flexbox/container queries, web.dev), design-system spacing/layout guides, NN/g articles, layout teardown posts; query `<layout topic> <year>`.

**Apply:** one primary action/focal point per view; establish spacing tokens; align to a consistent rhythm; vary section density deliberately; design mobile-first/360 and scale up; test at 360/390/768/1024/1440; no horizontal scroll; never inflate chrome/cards at the cost of the primary work area for tools.

## SVG — original icons and illustration

**Learn/refresh (things that change):** current SVG features and browser support (CSS variables in SVG, `currentColor`, masks/clipPaths, patterns, filters, gradients, `<symbol>/<use>`, SMIL vs CSS/WAAPI), optimisation tools (e.g. SVGO), accessibility (`role="img"` + `<title>`, `aria-hidden` for decorative), animation capabilities. Stability: viewBox + `preserveAspectRatio`, minimal anchor points, consistent stroke widths/joins/caps, geometry primitives, boolean ops in an editor.

**Where to look:** MDN SVG docs, web.dev/SVG articles, browser release notes, caniuse, icon-set docs for grid/stroke conventions, illustration/style resources, open illustration libraries (for patterns, licences and to learn construction — don't pass off others' art as your own).

**Apply:**
- **Icons:** draw original SVG icons on a consistent grid (e.g. 24px) with consistent stroke/fill logic; use `currentColor` or tokens so they theme; reuse via `<symbol>/<use>` or a small icon component map; avoid emoji as UI icons; check at 16/20/24/32px.
- **Illustration/system art:** one coherent art direction (limited palette, line/shape logic, texture) derived from the direction card; compose from simple shapes/paths first; add depth with layered shapes, gradients or patterns only when they serve the concept; ensure a memorable **signature element** (e.g. bespoke empty-state art, a mascot, a drawn motif) that belongs to this product.
- **Technical quality:** inline or external SVG, no raster fallback for vector art unless needed; optimise file size; accessible titles or aria-hidden; test dark/light and responsive scaling; respect `prefers-reduced-motion` if animated.

## Motion — keyframes and interaction

**Learn/refresh:** current web animation capabilities and APIs (CSS transitions/keyframes, WAAPI, View Transitions API, scroll-driven animations where supported — check baseline status), animation libraries' docs (e.g. Motion/Framer Motion, GSAP, Lottie/Rive if needed), easing curves (linear/ease-out/ease-in-out/custom cubic-bezier/springs), duration ranges by context, choreography (stagger, anticipation, follow-through, overlap), performance (animate transform/opacity, avoid layout thrash, will-change sparingly, 60fps, test low-end), reduced-motion patterns.

**Where to look:** MDN animation/easing docs, web.dev animation & performance articles, browser release notes, library docs, easing visualiser tools, motion pattern galleries; query `site:developer.mozilla.org animation`, `web animations performance <year>`, `view transitions <year>`.

**Apply:**
- Every animation answers **why** (feedback, continuity, attention, delight). Micro-interactions (button press/like/check) are short and snappy; page-level transitions get room to breathe. Choose easing by intent: ease-out for entrances/feedback, ease-in for exits, spring for personality — and test the feel by viewing, not guessing.
- Use CSS `@keyframes`/transitions for simple loops and micro-states; JS/WAAPI or a library only when orchestration/interruptibility demands it.
- Choreograph: one focal motion per view; stagger lists/cards subtly; don't animate everything at once. Make states (hover/press/success) feel alive — e.g. a like action should give immediate, satisfying feedback (scale, color fill, burst) with a reduced-motion fallback.
- Guard performance and accessibility: `prefers-reduced-motion`, keyboard operability, no flashing that risks seizures (follow WCAG motion guidance), test on a throttled CPU/real device where possible.

## Imagery, texture, iconography, depth

**Learn/refresh:** what types of imagery/illustration suit the brief (photography, 3D, flat vector, collage, grain/halftone/print texture, abstract shapes), current CSS capabilities (gradients, filters, backdrop-filter support, blend modes, masks), performance cost of heavy images/effects.

**Apply:** choose one visual world and stay consistent; generate original SVG/CSS art rather than stock clichés; check licences for any third-party asset; provide fallbacks for unsupported CSS/old devices; compress images (AVIF/WebP) and lazy-load; avoid generic "AI blobs/glows".

## Finish like a craftsperson

- Tokens → components → states → responsive → accessibility → performance → final polish.
- **Record in the project notebook:** tokens file/key values, the signature SVG/illustration asset and the signature motion (what/where/why), so later sessions and pages stay consistent.
- Look at the rendered page at real sizes (screenshot + vision if available; otherwise DOM/CSS checks): alignment, spacing rhythm, optical balance, contrast, copy tone, consistency, edge cases (long text, empty, error, 360px).
- Run a final **AI-slop + logo-swap + red-team audit**; fix the top 3 issues; report what you verified and what you did not, with research notes (learned → source + date → decision) and one line on what makes this ours.
