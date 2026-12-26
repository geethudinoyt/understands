# Visual Craft — Learn It Fresh, Apply It Well

On-demand depth for colour, type, layout, SVG and motion. No fixed palettes or recipes — look up current guidance (official docs, standards, practitioner sources) when you need it, then decide for this product.

## Colour
Learn/refresh: colour harmony (complementary, analogous, triadic, split-complementary, monochrome), temperature/value, 60-30-10, simultaneous contrast, cultural meaning, light/dark surfaces, semantic colours, gradient discipline. Sources: colour-theory articles, design-system colour docs, WCAG contrast, palette tools, perceptual colour spaces (OKLCH/CIELAB), contrast checkers.
Apply: define **roles** first (dominant surface, secondary, ink, muted, primary action, accents, semantic) as tokens; components use roles; check contrast for every pair (body ≥ 4.5:1, large ≥ 3:1, UI boundary ≥ 3:1); never colour alone for meaning; accents mark actions only; judge in context at real size. For tools with media, keep the work surface neutral enough that media colours read true.

## Typography
Learn/refresh: pairing (contrast of structure), type scales, line-height/measure, tracking at sizes, weights, numerals/OpenType, variable fonts, fallbacks, licensing. Sources: font libraries (Google Fonts, Fontshare), foundries, pairing showcases, design-system type docs; search `<pairing/scale topic> <year>`.
Apply: display voice + readable text face matching the direction; 4–6 step scale; limited weights; test at 390px; contrast over textures; body copy never in a display face.

## Layout & spacing
Learn/refresh: grid systems (12/8/4 columns, baseline), spacing scale, proximity, alignment, repetition, whitespace, scanning patterns, visual weight, responsive breakpoints, container queries, safe areas. Sources: MDN CSS Grid/Flexbox, web.dev, design-system layout docs, NN/g.
Apply: one primary action/focal point per view; spacing tokens; consistent rhythm; vary density deliberately; 360 → 1440; no horizontal scroll; **tools: work area dominates, compact chrome, no inflated cards**.

## SVG — original icons & illustration
Learn/refresh: current SVG features/support (CSS variables, `currentColor`, masks/clipPaths, patterns, filters, gradients, `<symbol>/<use>`, animation), optimisers (SVGO), accessibility (`role="img"` + `<title>`; `aria-hidden` for decorative). Stable: viewBox, few anchors, consistent stroke width/join/cap, simple geometry.
Apply:
- **Icons:** draw original SVGs on a consistent grid (e.g. 24px), consistent stroke/fill, `currentColor`/tokens, reuse, no emoji as UI icons, check 16/20/24/32px.
- **Illustration/system art:** one coherent direction (limited palette, line/shape logic, texture) from the direction card; compose from simple shapes; depth via layers/gradients/patterns only when they serve the idea; include a **signature element** (bespoke empty-state art, mascot, drawn motif).
- **Quality:** inline or external SVG, no raster fallback for vector, optimise size, titles/aria, dark/light + responsive, respect reduced-motion if animated.

## Motion — keyframes & interaction
Learn/refresh: current APIs (CSS transitions/keyframes, WAAPI, View Transitions API, scroll-driven animations — check baseline), library docs (Motion/Framer Motion, GSAP, Lottie/Rive), easing curves (linear/ease-out/ease-in-out/custom cubic-bezier/springs), duration by context, choreography (stagger, anticipation, overlap), performance (transform/opacity, will-change sparingly, 60fps, low-end), reduced-motion. Sources: MDN animation/easing, web.dev animation/performance, browser release notes, easing visualisers.
Apply: every animation answers **why** (feedback, continuity, attention, delight). Micro-interactions (press/like/check) short and snappy; page transitions room to breathe. Easing by intent (ease-out entrances/feedback, ease-in exits, spring personality) — verify by viewing. CSS keyframes/transitions for loops/micro-states; JS/WAAPI/library only when orchestration demands it. One focal motion per view; stagger lists subtly. State feedback should feel alive (like: scale/colour/burst) with reduced-motion fallback. Guard performance, keyboard operability, WCAG motion/flash limits; test on throttled CPU/real device where possible.

## Imagery, texture, depth
Choose one visual world and keep it consistent: photography, flat vector, 3D, collage, grain/halftone/print texture, abstract shapes. Prefer original SVG/CSS art over clichés; check licences; provide fallbacks for unsupported CSS; compress images (AVIF/WebP), lazy-load; avoid generic blobs/glows.

## Finish
- Tokens → components → states → responsive → accessibility → performance → polish.
- Record tokens, signature asset + motion in `.understands/project.md`.
- Look at real sizes (screenshot + vision if available; DOM/CSS otherwise): alignment, spacing rhythm, optical balance, contrast, copy, consistency, long text, empty, error, 360px.
- Final AI-slop + logo-swap + red-team pass; fix top 3; report verified / not verified with research notes and one line on what makes this ours.
