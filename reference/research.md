# Research — Find Out What Is True Now

Your memory is a snapshot. Research is a **method**, not a checklist. Do it only when the answer would change what you build (`research=yes`, budget `searches` ≤ 2), and only for what the repo/docs/memory can't answer.

## 1. Decide the question first

Write the decision question in one line: what would change my plan? If nothing would, skip the search. What's the freshness risk? Time-sensitive (APIs, pricing, best practice, platform limits, trends) → include the current year + "latest/current". Stable (language semantics, HTML basics) → don't search.

## 2. Query craft

A query is a filter, not a sentence:
- Start specific: `<product> <feature> docs`, `<product> changelog <year>`, `<product> release notes`, `<exact error text>`.
- Quote exact phrases/errors (strip local paths/IDs); add the constraint (`low-end android`, `offline`, `self-hosted`, `budget`).
- Operators when supported: `site:` trusted domains (official docs, github.com/org, mdn, web.dev), `after:YYYY`, `-noise`, `intitle:`. If ignored, fall back to quoted keywords + year.
- Search the decision (`postgres vs sqlite embedded desktop 2026 tradeoffs`), the failure (`<exact error> <library> <version>`), the successor (`deprecated`, `replaced by`, `alternatives`).
- Reformulate instead of repeating: official name, quoted term, site restriction, changelog/issue tracker.
- If the host supports parallel tool calls, fire two different-angle queries at once (official docs + problems/alternatives). Stop when the decision question is answered; widen only on conflict, missing answer, or high stakes.

## 3. Open, don't trust snippets

Open the 2–4 best results; prefer readable/raw/official versions if a page is JS-heavy. Check **date** and **version scope**. Extract only the fact(s) that answer the question. Never claim you checked something you only saw in a snippet.

## 4. Judge sources

1. **Primary:** official docs, specs (W3C/WHATWG/RFC), changelogs/releases, source/tests/issues/PRs, registries (npm/PyPI/crates) with dates, platform docs (MDN, caniuse, WebKit/Chrome release notes).
2. **Maintainer/engineer write-ups** — dated, method shown, tradeoffs acknowledged.
3. **Community:** GitHub issues (open + resolved, recent), Stack Overflow (votes *and* date *and* accepted answer validity), Reddit/HN for "is this still a problem in practice".
4. **Avoid as evidence:** SEO farms, undated listicles, unsourced AI summaries, competitor marketing, anything without a date.

Green flags: last-updated/version note, official domain, current API examples, primary links. Red flags: missing/stale date, outdated syntax, no attribution, version not mentioned. Conflict → prefer more primary, more recent, more specific; note both and which you follow.

## 5. Freshness tactics

Current year/"latest" in the query; prefer living docs (`/docs/`, `/changelog`, `/releases`, registry version pages); `after:YYYY`; check release notes first for fast-moving ecosystems; verify "best practice" against newest official guidance; if no recent evidence, say so and date what you have.

## 6. The user's world

"Best" depends on context: hobby/client/company/startup · audience/lang/region · devices/specs · budget/timeline/stack · existing data/brand. Infer from repo/conversation/notebook; ask only the 1–2 answers (question tool) that change the plan.

## 7. Report

```
Finding: <fact that changes the plan> (source, date checked).
Implication: <what we do differently>.
Still unsure: <what couldn't be verified>.
```

Keep 1–2 links; put the ledger in `.understands/project.md`. If research changed the plan, say what changed. Never silently present old info as current. (For design/UI research, see `ui-craft.md`.)
