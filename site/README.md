# understands — website

Source of **https://understands.pages.dev**, hosted on **Cloudflare Pages** (direct upload, project name `understands`).

## Files

| File | Purpose |
|---|---|
| `index.html` | The landing page (hero + live triage preview, gap, 8-step loop, UI craft bento, small-by-design stats, commands, install, FAQ) |
| `styles.css` | Design tokens + all styles ("Field Notes" direction: paper + ink, signal orange + teal + highlighter yellow, Fraunces / Instrument Sans / JetBrains Mono) |
| `main.js` | Triage playground (mirrors `scripts/triage.py` outputs for 5 sample prompts), install tabs (OpenCode, Claude Code, Any agent install prompt) + copy button, scroll reveal, reduced-motion handling |
| `favicon.svg`, `og.png`, `og.svg` | Original SVG mascot mark + social preview card (`og.png`, 1200×630, used by WhatsApp/Twitter/iMessage meta tags; `og.svg` is the vector source card) |
| `robots.txt`, `sitemap.xml`, `llms.txt` | Discoverability for search engines and AI answer engines |
| `404.html` | Branded not-found page |
| `_headers` | Security headers + cache hints for Cloudflare Pages |

No build step — static files only.

## Deploy (Cloudflare Pages)

1. Cloudflare dashboard → **Workers & Pages → Create application → Pages → Direct upload**.
2. Project name: `understands`.
3. Upload the contents of this folder at the archive root (zip or folder).
4. Live at **https://understands.pages.dev**.

Or with Wrangler (needs `CLOUDFLARE_API_TOKEN` + `CLOUDFLARE_ACCOUNT_ID`):

```bash
npx wrangler pages deploy site --project-name=understands
```

## Design notes (this page followed the understands UI loop)

- **Product form:** marketing / content site (nav + sections + FAQ), not an app shell.
- **Research:** 2026 landing patterns — bento feature grid, giant-type hero, editorial serif typography, light canvas + warm neutral borders + sparse accent colour.
- **Direction:** "Field Notes / Translation Desk" — warm paper, ink, signal orange, teal, highlighter yellow; Fraunces display + Instrument Sans body + JetBrains Mono labels; hard offset shadows on interactive cards.
- **Signature elements:** the happy speech-bubble agent mascot (brand mark, favicon, OG card — cream bubble face, spark antenna, rosy cheeks, yellow listening wave), live triage "notebook card", app-shell / research-rings / A-B demo diagrams, ticker strip, easing-curve specimen.
- **Motion:** ticker marquee, scroll reveal, triage result swap, copy confirmation — all disabled under `prefers-reduced-motion`.
- **QA:** Playwright desktop 1440 + mobile 390, zero console/page errors, no horizontal scroll, all anchor targets exist, chips/tabs/copy verified, reduced-motion verified, live deployment verified.
