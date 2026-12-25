# Research — Learn How the World Works Today

The agent's memory is a snapshot. The world moves. **If a request depends on "current best practice", look it up before building.**

## When to research (before acting)

- The user asks for "better SEO", "AI discoverable", "modern", "fast", "accessible", "secure", "production ready" — the definition changes over time.
- Platform, device, format or spec limits are involved (browsers, mobile APIs, store policies, file formats).
- The user names a product, tool, platform, or library you are not certain about **today**.
- The user's domain is unfamiliar and a 30-second search would change the architecture.
- Something sounds like it used to be true (a checklist, a default, a "best practice").

Do **not** research: plain coding, repo facts you can read, or anything the user's own code/docs answer.

## The stale-checklist trap (worked example)

A few years ago, "good SEO" mostly meant `robots.txt` + `sitemap.xml` + meta tags. Today — and this already shifts again — it also includes making content readable by AI answer engines: things like `llms.txt` and other markdown/agent-readable resources, clean structured data, crawler access policies for AI bots, and semantic HTML.

If the user says "improve SEO" in 2026 and you only ship the old checklist, the site is incomplete. If you hardcode today's list into the skill, it will be stale in 2028. So: **research the current state every time it matters, and date your findings.**

## How to research

1. Prefer **primary sources**: official docs, registries, specs, the project's own release notes.
2. Check dates. A 2022 blog post about a 2026 API is a warning sign, not a reference.
3. Search 2–3 angles: the thing itself, community consensus/issues, and a skeptical "problems with" query.
4. Timebox it — a few good searches, then decide. Don't research indefinitely to avoid building.
5. Report what you found in one line and say what it implies: "Current advice for AI discoverability (checked today) adds `llms.txt`; adding it alongside your existing robots/sitemap." If the source is uncertain, say so.
6. If no web access is available, say what you are unsure about rather than asserting the present.

## The user's world, not just the web's

"Best" is relative to the user's context. Establish enough of it to choose well:

| Question | Why it changes the build |
|---|---|
| Hobby, client work, company product, or fundable startup? | Security, auth, tests, budget, polish, deploy target |
| Who is the audience (age, region, language, skill)? | Tone, UX density, accessibility, localization, device class |
| Which devices / specs? High-end, mid-range, low-end, unknown? | Bundle size, animation, offline, performance budget, framework choice |
| Budget / timeline / existing stack? | Managed services vs self-hosted, refactor vs rebuild |
| Existing data, users, brand, or constraints? | Migration, compatibility, look and feel |

Do not interview the user with this table. Infer what you can from the repo and conversation, state assumptions, and ask only the 1–2 answers that would change the plan — through the structured question tool.

## Keep the skill fresh

Do not put fast-changing facts into `SKILL.md` or `fuzzy-terms.md`. Put only the **triggers to research** here (like the SEO example above), and let runtime research supply the current facts.

At the end of a session, if you learned a rule that will likely outlive the year (e.g. "the user's audience is low-end Android — avoid heavy JS"), save it to memory; if it's current external fact, cite it in the response and move on.
