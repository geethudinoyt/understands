# Fuzzy Terms — Decoding Table

A starting point, not scripture. Precedence is always:

**user memory > explicit user words > domain convention > this table.**

| What they said | What they usually mean | What it does NOT mean | Low-stakes default | Ask when |
|---|---|---|---|---|
| "make it better" | They saw a specific flaw they lack words for — visual, flow, content, or speed | "Rewrite everything my way" | Inspect and name 2–3 concrete flaws; fix the most obvious one; state the assumption | You cannot find a concrete flaw, or the project is theirs and the taste is central |
| "not AI slop" / "looks AI-generated" | The generic template look: one purple/indigo gradient, Inter everywhere, emoji icons, three feature cards, vague copy, no distinct point of view | "Add one more color / more animation" | Real palette (see colorful), a display/text type pairing, real icon set or custom SVGs, intentional layout, concrete copy | Visual identity is the deliverable |
| "colorful" / "use more colors" | A palette with roles: primary + secondary + 1–2 accents; color used with intent | Rainbow flashing, every element a different color, or "more saturated purple" | Multi-accent palette (60-30-10), accents on actions/highlights | "Colorful" is the whole brief (e.g. a brand or landing page) |
| "comic book" / "comic style" | Bold outlines, flat saturated colors, halftone dots, offset shadows, speed lines, hand-lettered display type, punchy rhythm | A grid of comic panels; slapping a superhero image on a site | Bold ink-style borders, bright flat palette, offset hard shadows, display font with character | Whole visual identity is being defined |
| "modern" | Depends on era and domain: clean grid + good type (Swiss/minimal), soft depth (glass), or expressive layout (bento) | Automatically gradients, glassmorphism, or animations | Clean type, generous spacing, restrained palette, subtle motion | It is the primary visual direction |
| "clean" / "minimal" | Less decoration, clear hierarchy, strong grid, whitespace, limited palette | Empty / unfinished / gray | Reduce palette and borders; improve spacing and hierarchy | Whole design is in scope |
| "professional" | Trustworthy, consistent, restrained; correct states and details | Boring or corporate-blue | Consistent tokens, restrained color, proper error/loading/empty states | Brand or client deliverable |
| "premium" | Restraint, fine typography, depth, whitespace, small considered details, slow motion | Gold, serif, and black only | Refined type scale, muted palette, subtle shadows/motion | Whole visual direction |
| "make it pop" / "more exciting" | Stronger contrast, bigger type, bolder accent, motion or a focal point | Turning everything up until it vibrates | Add one strong focal point and stronger contrast; hold the rest | Public landing / promo hero |
| "boring" / "plain" | Missing visual interest, not missing features: no hierarchy, no focal point, no accent | "Add more features/animations" | Strengthen hierarchy, add accent and one motion beat | You cannot tell if it is content, layout, or style |
| "make it faster" | A measured bottleneck | "Rewrite in a faster language" | Measure first (load, render, query), fix the largest demonstrated cost | Stack rewrite is being proposed |
| "improve SEO" / "better SEO" | Discoverable and readable by search engines **and today's AI answer surfaces**: technical hygiene, content, structured data, crawlability | Keyword stuffing, meta tags only | Research current best practice (see research.md), fix structure + content + technical basics | Public site traffic is the goal |
| "production ready" | Error handling, tests, logging, config/secrets, migrations, deploy path, rollback | "Add a README" | A short gap list; ask which risks matter before hardening | Shipping to real users/money |
| "scalable" | Not falling over at the expected next order of magnitude — depends on user numbers | "Kubernetes and microservices" | Ask expected concurrency/users; scale for that | Architecture is being chosen |
| "secure" | Threat model + concrete controls (authn/authz, input handling, secrets, dependency hygiene) | "Add a padlock icon" | Ask what data and who attacks; fix obvious basics; list what is not covered | Real user data / payments |
| "simple" | Fewer steps, fewer concepts, less choice | Feature-poor or ugly | Reduce to the one primary action per screen/flow | It is a product-level direction |
| "make it like <X>" | X's specific qualities (tone, density, motion, visual system), not a clone | Copying X wholesale | Name 3 qualities of X that fit the user's content; apply those | The reference is ambiguous or legally sensitive |
| "feels empty" | Missing density or content, not missing decoration | "Fill it with icons" | Add real content blocks / stronger vertical rhythm | You cannot tell what is missing |
| "make it unique" | A distinct point of view: a deliberate type, palette, layout, or interaction signature | Random novelty | Pick one sharp direction and carry it consistently | Whole identity |

## How to use this table

1. **Decode out loud, briefly.** "Taking 'comic book' as bold outlines + flat bright color + halftone + offset shadows, not a panels layout."
2. **Respect the NOT column.** Most bad outputs come from a wrong literal reading.
3. **Prefer the user's recorded meaning** from memory over the default.
4. **If the term is in the table and stakes are high**, still offer a 2-option demo rather than assuming.
5. **Add new terms** as you learn them — see CONTRIBUTING.md.
