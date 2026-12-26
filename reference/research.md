# Research — How to Find Out What Is True Right Now

Your training memory is a snapshot. The world moves. This file describes **how to research** — not a list of facts to paste. The same method works for a library choice, a platform limit, a current design trend, an error message, a pricing page, or a rule you have never heard of.

Do **not** research everything. Research only when the answer would change what you build, and the plan's `research` flag (from triage) is on. Budget: the `searches` number in the plan (max 2 by default).

## 1. Before you search — decide the question

Write (mentally or in the brief) the exact question you need answered, in one line. Then ask:

1. **What decision does this answer?** If nothing you build would change, skip the search.
2. **What do I already have?** Check the repo, its docs/manifests, the user's files, saved memory, and conversation first. Never search for what you can read locally.
3. **What would change my plan?** Search for that difference only — not the whole topic.
4. **What is the freshness risk?** If the fact can change monthly (APIs, pricing, best practice, platform limits, trends), say "current/latest" and include the current year. If it is stable (binary search semantics, HTML basics), don't search.

Good question: "Does the current OpenCode config format still support X, as of this year?"
Bad question: "Tell me everything about OpenCode."

## 2. How to search — query craft

Think of a query as a **filter**, not a sentence. Each extra word narrows.

- **Start specific.** `<product> <feature> docs`, `<product> changelog <year>`, `<product> release notes`, `<error text>`.
- **Quote exact terms.** `"exact phrase"` stops the engine from paraphrasing away the thing you need. Errors: copy the exact error line, strip local paths and IDs.
- **Use qualifiers deliberately** (where the engine supports them):
  - `site:` for a domain you trust — `site:docs.python.org`, `site:developer.mozilla.org`, `site:github.com/<org>`, `site:news.ycombinator.com`.
  - `after:YYYY` / `before:YYYY` (or just the year) for recency on fast-moving topics.
  - `-term` to remove a dominant noise word; `intitle:` when the term must be in the title.
  - If an engine ignores an operator, fall back to quoted keywords + the year.
- **Search the decision, not the topic.** Compare: `postgres vs sqlite embedded desktop 2026 tradeoffs` beats `databases`. Add the *constraint* ("offline", "low-end Android", "self-hosted", "budget").
- **Search the failure, not the symptom.** `<exact error message>`, `<library> <function> unexpected behavior`, `<feature> not working <version>`.
- **Search the successor / alternative.** `<thing> deprecated`, `<thing> replaced by`, `<thing> vs <alternative> <year>`, `<thing> alternatives`.
- **Reformulate instead of repeating.** If the first query returns noise, change words: switch to the official name, drop generic words, quote a term, add a site restriction, or search the changelog/issue tracker directly. Two well-aimed queries beat six vague ones.
- **One query can answer several things** when the constraint is in it (`low-end android animation performance budget 2026`).

**Triangulate when it matters.** If the host supports parallel tool calls, fire your 2 queries at once (e.g. one official-docs query + one "problems/deprecated/alternatives" query) instead of waiting in sequence. Use different angles for the two queries rather than synonyms. When you need to *see* something (UI references, a product's layout, a chart), don't rely on text snippets: open the page with the browser/screenshot tool and look at it if vision is available — see `ui-craft.md`.

**Search budget and stopping rule:** default ≤ 2 searches (honour the plan). Stop as soon as the decision question is answered with a source you trust. Widen only if sources conflict, the answer is missing, or the stakes are high (money, security, data loss).

## 3. Open, don't trust snippets

A snippet is a lead, not evidence. After the search:

- Open the 2–4 most promising results with the fetch/browser tool.
- Prefer pages you can actually read; if a page is JS-heavy or blocked, try the official docs' raw/print/markdown version, the GitHub README, or another source.
- Check the **date** and the **version scope** on the page. "Works on v2" is not "works on v5".
- Extract only the fact(s) that answer the question. Don't read a whole 3000-word post when the answer is one paragraph.
- Never claim you checked something you only saw in a snippet.

## 4. How to judge a source — hierarchy and tells

**Trust order (highest first):**

1. **Primary sources** — official documentation, specifications (W3C/WHATWG/RFC/IETF), release notes/changelogs, the project's own source, tests, and issues/PRs; registry pages (npm, PyPI, crates.io) with version dates; browser/platform docs (MDN, caniuse, WebKit/Chrome release notes).
2. **Maintainer/engineer write-ups** — dated, shows method, acknowledges tradeoffs.
3. **Community signal** — GitHub issues (open *and* resolved, sorted recent), Stack Overflow (check vote count *and* date *and* whether the accepted answer is outdated), Reddit/HN (useful for "is this still a problem in practice?", not for specs).
4. **Avoid as evidence** — SEO content farms, undated listicles, "top 10" sites with no author, AI-generated summaries with no linked source, marketing pages for a competitor's product, and any page that can't tell you when it was written.

**Red and green flags:**

- Green: visible last-updated/version note; official domain; code examples that match current APIs; links to the primary source.
- Red: "updated" date in the future or missing; stale API syntax; copied text with no attribution; comment section contradicting the article; version number not mentioned.

**When sources conflict:** trust the more primary, more recent, more specific one. If it still matters, note both, say which you follow and why, and tell the user "sources disagree; official docs say X as of <date>."

## 5. Freshness — how to deliberately get the latest

- Put the current year or "latest"/"current" in the query when the fact is time-sensitive.
- Prefer URLs that are *living documents*: `/docs/`, `/changelog`, `/releases`, official blogs' newest post, package registry version pages.
- Add `after:2025` (or the current year-1) to force recent results; if supported.
- For fast-moving ecosystems, check the **release notes/changelog first** rather than reading blog posts about it.
- Verify "best practice" claims by looking for **the newest official guidance or a dated expert post**; if none is recent, mark the advice as potentially stale in the brief.
- If you cannot find current evidence, say so and proceed with the date you have — never silently present old info as current.

## 6. Research the user's world, not just the web

"Best" is relative to the user's context. Infer what you can from the repo, files, and conversation; ask only the one or two answers that would change the plan (via the structured question tool):

| Dimension | Why it changes the build |
|---|---|
| Hobby, client work, company product, or funded startup? | security, auth, tests, polish, deploy target, budget |
| Audience (age, region, language, skill) | tone, density, accessibility, localization, device class |
| Devices / specs (high-end, mid-range, low-end, unknown) | bundle size, animation, offline, performance budget, framework |
| Budget, timeline, existing stack, constraints | managed vs self-hosted, refactor vs rebuild, what not to touch |
| Existing users/data/brand | migration, compatibility, look and feel |

## 7. How to report research

Do not dump search results. Deliver the decision-relevant output in one short block:

```
Finding: <the fact that changes the plan> (source, date checked).
Implication: <what we will do differently>.
Still unsure: <what could not be verified>.
```

Keep links to the 1–2 sources worth citing. If research changed the plan, say what changed relative to your initial assumption.

## 8. Worked thinking (examples of the method, not fixed answers)

- **"Make my site discoverable by AI search"** → fresh topic → include current year, open official/current guidance and a dated expert post, note that this shifts over time, then decide what to add. Do not rely on the 2020 SEO checklist.
- **"Should I use library A or B?"** → search `<A> vs <B> <current year> <constraint>`, open A's and B's official docs/changelogs, check latest release dates, read recent issues on the main pain point, decide and name what you gave up.
- **A platform limit** (e.g. "can a low-end Android handle this animation?") → search `site:developer.android.com`/`site:web.dev` + the specific constraint, open the current doc, report the number and the date.
- **An error** → search the exact error text in quotes (plus library + version), open the issue/Stack Overflow answer, check it matches the installed version, apply.
