---
name: indexation-control
description: >-
  Control exactly which pages Google indexes — robots.txt, meta robots, X-Robots-Tag,
  canonical tags, and noindex strategy — and keep low-value URLs out of the index without
  blocking crawl. Covers the difference between crawl control and index control, fixing
  index bloat, and diagnosing "crawled/discovered — currently not indexed". Works for any
  site. Use when the request is to manage indexation, fix index bloat, keep pages out of
  Google, choose between noindex / robots.txt / canonical, control what gets indexed, or
  design an indexation strategy. Trigger on: "indexation control", "noindex", "robots.txt",
  "meta robots", "X-Robots-Tag", "canonical strategy", "index bloat", "stop indexing this",
  "keep pages out of Google", or "control what Google indexes".
  Pairs with `technical-seo-audit`, `crawl-budget-management`, and `faceted-navigation`.
metadata:
  version: 0.1.0
---

# Indexation Control

This skill decides, page by page and pattern by pattern, **what Google should index and
how to enforce it** — using the right directive for each goal. Most indexation problems
come from one root confusion: mixing up *crawl control* (robots.txt) with *index control*
(noindex/canonical). Get that distinction right and index bloat, leaked filter URLs, and
"crawled — currently not indexed" mostly resolve.

## When to use this skill

- `site:` count is far larger than the number of real pages (index bloat).
- Low-value URLs (filters, search results, tag archives, params) are in the index.
- GSC shows large "Crawled — currently not indexed" or "Discovered — currently not indexed".
- You need to keep a page accessible to users but out of search results.
- Designing the index strategy for a new template or section.

## Before you start

Pull GSC → Indexing → Pages and note the "Indexed" count vs. the count of pages you
actually want indexed. Read `seo-foundation.md` for which templates matter. The first
question for any URL pattern is always: *should this be indexed at all?*

## The core distinction (get this right first)

| Goal | Use | Do NOT use |
|---|---|---|
| Keep a page **out of the index** but let crawlers reach it | `noindex` (meta or header) | robots.txt `Disallow` |
| Stop crawlers **fetching** a URL pattern (crawl budget / traps) | robots.txt `Disallow` | — |
| Consolidate **duplicates** to one preferred URL | `canonical` | noindex (it drops the page entirely) |
| Block indexing of a **non-HTML file** (PDF, image) | `X-Robots-Tag` HTTP header | meta tag (files have no HTML head) |

**The trap:** `Disallow` in robots.txt blocks *crawling*, so Google never sees a `noindex`
on that URL — and the URL can still appear in results as a bare link. **Never** combine
`Disallow` with `noindex` on the same URL; the disallow hides the noindex. To remove a page
from the index, it must be **crawlable** and carry `noindex`.

## The directives

**robots.txt** — crawl control only.
```
User-agent: *
Disallow: /search          # internal search results (crawl trap)
Disallow: /*?sessionid=    # session params
Allow: /                   # everything else
Sitemap: https://example.com/sitemap.xml
```
Use it for crawl traps and infinite parameter spaces — not to remove indexed pages.

**Meta robots** — index control on HTML pages, in `<head>`:
- `noindex, follow` — drop from index, still pass link equity through the page's links.
- `noindex, nofollow` — drop and don't follow (rare; usually you want `follow`).
- `index, follow` — the default; no tag needed.

**X-Robots-Tag** — index control via HTTP header (for non-HTML and at scale):
```
X-Robots-Tag: noindex
```

**Canonical** — duplicate consolidation, in `<head>`:
- Self-referential on the preferred version; points to the preferred URL on duplicates.
- A *hint*, not a directive — Google can override it if signals conflict.

## What to keep out of the index (typical)
- Internal search results (`/search?q=`) — `noindex` (often `Disallow` too if it's a trap).
- Faceted-filter combinations with no demand — `noindex,follow` or canonical (see faceted-navigation).
- Thin tag/date archives with few posts — `noindex` or consolidate.
- Cart, checkout, account, thank-you pages — `noindex`.
- Staging/dev environments — `noindex` **and** access control (never rely on robots.txt alone).
- Paginated pages where only page 1 should rank — canonical to page 1 (or self-canonical if deep pages have unique value).

## Diagnosing GSC indexation states
- **"Crawled — currently not indexed"** → a *quality* signal, not a directive problem. The
  page was seen and judged not worth indexing: thin, duplicate, or low-value. Improve it or
  intentionally noindex/consolidate it.
- **"Discovered — currently not indexed"** → a *crawl* signal. Google knows it exists but
  hasn't prioritized crawling it — usually crawl-budget or weak internal linking. Improve
  internal links and crawl efficiency (see crawl-budget-management).
- **"Duplicate without user-selected canonical"** → add an explicit canonical.
- **"Excluded by noindex"** → confirm it's intentional.

## Removing already-indexed pages
1. Ensure the URL is **crawlable** (not Disallowed) and serves `noindex`.
2. For urgent removal, use GSC → Removals (temporary, ~6 months) while the `noindex` propagates.
3. Wait for re-crawl; the page drops from the index on the next crawl.
4. Once removed, you *may* then Disallow the pattern to save crawl budget — but only after
   the noindex has taken effect.

## Output format
1. **Index strategy table** — per URL pattern: index / noindex / canonical / disallow, with rationale.
2. **Directive changes** — exact robots.txt rules, meta/X-Robots-Tag tags, and canonicals to deploy.
3. **Index-bloat list** — patterns currently indexed that should not be, with the fix per pattern.
4. **GSC state diagnosis** — what each "not indexed" bucket means here and the action.
5. **Removal plan** — for pages that must come out now, the crawlable-noindex + Removals sequence.

## Common pitfalls
- **`Disallow` + `noindex` on the same URL.** The disallow hides the noindex, so the page can't be removed and may stay indexed as a bare link.
- **Using robots.txt to deindex.** It blocks crawl, not indexing — the wrong tool for removal.
- **`noindex` on canonicalized duplicates.** Canonical consolidates; noindex deletes — pick the one that matches the goal.
- **Relying on robots.txt to hide staging.** Disallowed URLs still leak; use real auth.
- **Noindexing a page that has backlinks** without `follow`, stranding its link equity.

> Confirm every directive against the live response (view source / response headers / GSC URL Inspection) — assumed directives are a top cause of indexation bugs. Tag anything unverified `(assumption)`.

## Related Skills
- **technical-seo-audit** — surfaces indexation issues as part of the full audit.
- **crawl-budget-management** — crawl control and "discovered — not indexed" at scale.
- **faceted-navigation** — index strategy for filter/parameter URLs specifically.
- **redirects-and-status-codes** — the status-code side of removing and consolidating URLs.
- **content-audit-refresh** — fixing the thin content behind "crawled — not indexed".
