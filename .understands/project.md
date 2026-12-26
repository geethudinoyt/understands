# Project notebook — understands website

## Goal & audience
- Goal: a single-page marketing/landing site for the `understands` agent skill (`understands.pages.dev`), hosted on Cloudflare Pages.
- Audience: developers who build with coding agents (OpenCode, Claude Code, Codex…), tired of vague prompts shipping the wrong thing.
- Primary job: explain the skill clearly, show the loop + triage playground, drive to GitHub / install.

## Constraints & out of scope
- Static site only (Cloudflare Pages), no build step, no external images; Google Fonts allowed.
- Name: `understands` — no hyphens, lowercase.
- Accessibility floor: WCAG AA contrast, focus states, keyboard, reduced motion, semantic HTML.
- Out of scope: docs portal, blog, auth, dashboard.

## Chosen direction
- Name: **Field Notes / Translation Desk**
- Idea: a warm editorial field guide for a sharp tool — paper + ink + signal orange/teal/yellow, giant Fraunces headline with italic emphasis, a live triage "notebook card", original SVG diagrams, ticker strip.
- Palette roles: paper #F3ECDF (dominant) · surface #FBF7EE · ink #1B1611 (text/actions) · muted #6E6357 · orange #C9482C (accent/actions) · teal #1F6F6A (secondary) · yellow #F2C64B (highlighter) · line #D8CCB8.
- Type: Fraunces (display, optical serif) + Instrument Sans (text) + JetBrains Mono (labels/code).
- Layout rhythm: generous editorial hero, 3-column gap story, numbered loop list, 12-col bento grid, dark stats band, terminal command cards, tabbed install terminal, FAQ accordion.
- Signature element: hero "translation" motif + live triage card; original inline SVG diagrams (app shell, research rings, A/B demos, easing curve); ticker "No preset themes • Research before pixels • …".
- Signature motion: ticker marquee, scroll-reveal fade/translate, triage card output swap, copy-button confirmation — all with `prefers-reduced-motion` fallback.

## Tokens & components
- CSS custom properties in `site/styles.css` (`--paper`, `--ink`, `--orange`, `--teal`, `--yellow`, `--line`, fonts, radii, shadows).
- Components: `.btn` (ink/ghost/small/large), `.card`, `.chip`, `.kicker`, `.reveal`, `.loop-item`, `.bento-card`, `.terminal`, `.faq details`.

## Decisions & why
- 2026-12-26 — Content-site product form: nav + editorial sections + FAQ; no app shell needed (this is a landing page, not a tool).
- 2026-12-26 — Live triage card data comes from actual `scripts/triage.py` output for 5 sample prompts (client-side preview only, labelled as such).
- 2026-12-26 — Use Google Fonts (Fraunces, Instrument Sans, JetBrains Mono) with system fallbacks; self-contained CSS/JS.
- 2026-12-26 — Add `robots.txt`, `sitemap.xml`, `llms.txt`, 404 page, `_headers` (AI-discoverability practice the skill itself teaches).

## Research ledger (claim — source — date checked)
- 2026 landing patterns: bento grids, giant-type heroes, editorial layouts, serif typography are active trends — AYDesign "SaaS landing page design trends 2026"; Sophie Evans "Web design trends 2026"; Arche serif landing pages directory — checked 2026-12-26.
- Dev-tool pages often pair light canvas + warm neutral borders + sparse accent colour — Devault "Algorithmic Editorial" notes — checked 2026-12-26.
- Deploy: Cloudflare Pages direct upload via `wrangler pages deploy <dir> --project-name=<name>` with `CLOUDFLARE_API_TOKEN` / `CLOUDFLARE_ACCOUNT_ID` or interactive login — Cloudflare docs "Use Direct Upload with continuous integration" — checked 2026-12-26.

## Open questions
- None for launch. Later: custom domain (optional), real-device Safari/iOS pass.

## Verified / not verified
- Verified: local Playwright screenshots at 1440 / 390, zero console/page errors, no horizontal scroll, all anchor targets, interactive triage chips, install tabs, copy-to-clipboard, reduced-motion (reveal visible, ticker animation off).
- Verified live: https://understands.pages.dev (HTTP 200, title/h1, triage chip switch, mobile 390 no overflow, 404 status + home link, `_headers` security headers: x-content-type-options, x-frame-options, referrer-policy).
- Not verified: real devices / screen reader / Windows High Contrast; Safari/iOS; og image rendering on social platforms.
