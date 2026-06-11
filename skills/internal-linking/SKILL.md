---
name: internal-linking
description: >-
  Build and optimize internal linking strategy — link discovery, anchor text optimization,
  PageRank distribution, topic cluster linking, orphan page recovery, and internal link
  auditing. Works for any site type and any content structure. Use when the request is to
  improve internal links, build a linking strategy, find and fix orphan pages, optimize
  anchor text for internal links, distribute PageRank to important pages, connect topic
  clusters, or audit current internal link structure. Trigger on: "internal linking
  strategy", "orphan pages", "link equity", "internal link audit", "PageRank flow",
  "connecting blog posts", "anchor text for internal links", or "topic cluster linking".
  Pairs with `site-architecture`, `topical-authority`, and `content-strategy`.
metadata:
  version: 0.1.0
---

# Internal Linking

This skill builds and optimizes **internal link architecture** — the network of
hyperlinks between pages within the same domain that distributes PageRank, signals topic
relationships, and guides crawlers to important content. It is one of the
highest-leverage SEO optimizations precisely because it is entirely under the site owner's
control — no outreach, no waiting. You can re-point authority to a priority page the same
day you decide it matters.

## When to use this skill

- A new piece of content has been published and needs link equity flowing to it.
- Important pages (products, landing pages, service pages) have few or no internal links.
- A crawl audit has revealed orphan pages (no internal links pointing to them).
- Topic cluster content is not linked to its pillar page.
- Anchor text across internal links is generic ("click here", "read more", "here").
- A ranking audit shows high-priority pages receiving little PageRank from the site.
- Post-migration: verifying that redirect chains haven't broken internal link flow.

## Before you start

Read `seo-foundation.md` for the priority page list and topic structure. If unavailable,
ask for the site URL and identify the top 5–10 pages the site most needs to rank for.

## Internal link types and their SEO value

| Link type | SEO value | Notes |
|---|---|---|
| **Contextual links** (within body content) | Highest | Most valuable — natural placement, clear relevance, read by users |
| **Navigation links** (main nav, footer) | High | Appear on every page; pass significant equity; signal top-level hierarchy |
| **Sidebar / widget links** | Medium | Consistent but less contextually relevant; avoid over-linking same targets |
| **Breadcrumb links** | Medium | PageRank + hierarchy signal; implement with schema |
| **Related posts / products** | Low-medium | Automated suggestions; lower contextual relevance |
| **Image links** (using alt text as anchor) | Medium | Alt text functions as anchor text for image links |

## Anchor text optimization

**Anchor text** is the visible, clickable text of a hyperlink. It signals the topic of
the linked page to search engines.

**Anchor text distribution for internal links:**
- **Descriptive/keyword-rich** (40–50%): naturally includes the target page's primary
  keyword or a close variant. *Example: "our keyword research guide"*
- **Partial match** (20–30%): includes part of the keyword phrase. *Example: "read
  our research guide"*
- **Branded** (10–15%): company or site name. *Example: "Acme's SEO guide"*
- **Generic** (10–20%): "read more", "learn more", "click here" — acceptable in small
  amounts but provides no keyword signal. Minimize.
- **Naked URL** (< 5%): `www.example.com/seo-guide` — avoid for internal links.

**Rules:**
- Vary anchor text naturally — exact-match repetition for internal links is acceptable
  (unlike external links where exact-match over-optimization risks a penalty), but
  variation reads more naturally.
- Match anchor text to the target page's primary keyword.
- Never link to the current page from itself (self-link) — it is a non-signal.

## Topic cluster linking pattern

Every topic cluster requires three types of internal links:

1. **Pillar → all cluster pages** — the pillar page must link to every supporting
   article in its cluster. This passes authority from the pillar (usually the strongest
   page) to cluster pages and signals the cluster relationship.
2. **All cluster pages → pillar** — every cluster article must link back to the pillar.
   This reinforces the pillar's authority and creates a return path for users.
3. **Cluster page ↔ cluster page** — each cluster article should link to 2–3 related
   articles within the same cluster. Creates a web of topical relevance.

**Linking rule for clusters:** If a cluster article mentions a topic covered by another
article in the same cluster, link to it with a relevant anchor.

## PageRank flow strategy

PageRank flows from pages that receive many external links (high-authority pages) to
pages they link to. Maximizing this flow to priority pages:

1. **Identify high-authority pages** — use a backlink tool to find the site's most linked-to
   pages (highest URL Rating/Domain Authority). These are your "link reservoirs."
2. **Identify priority target pages** — the pages you most need to rank (from
   `seo-foundation.md` or the keyword research output).
3. **Add contextual links from reservoirs to targets** — where topically relevant,
   add a contextual internal link from a high-authority page to a priority target.
4. **Avoid dilution** — pages with 100+ internal links lose most of their equity per
   link. Keep internal links per page under 100; aim for 50–75 on content pages.

## Orphan page audit and fix

Orphan pages have no internal links pointing to them. They receive no PageRank, are
discovered only through the sitemap (if submitted), and rank poorly or not at all.

**Finding orphan pages:**
1. Export a full crawl from a site crawler (all internal URLs).
2. Export all pages receiving at least 1 session from GA4 (organic filter).
3. Export the XML sitemap URLs.
4. Pages in the sitemap or GA4 but NOT in the crawl's "inlinks" list = orphans.

**Fixing orphans:**
- For high-value orphans: add contextual links from the most topically relevant pages
  in the same section.
- For low-value thin orphans: evaluate whether the page should exist; if not, consolidate
  with a related page or remove and redirect.

## Internal link audit workflow

1. **Crawl the site** — a site crawler. Export internal links with anchor
   text and source/destination URLs.
2. **Check inlink counts per page** — identify pages with 0 inlinks (orphans) and pages
   with 1–2 inlinks that are supposed to be important.
3. **Review anchor text distribution** — are high-priority pages receiving descriptive
   anchors or generic ones?
4. **Check for broken internal links** — 4xx responses on internal links waste crawl
   budget and create poor user experience.
5. **Check for redirect chains** — internal links pointing to 301 redirects should be
   updated to point directly to the final destination.
6. **Identify over-linked pages** — pages receiving far more internal links than their
   priority warrants (over-linking dilutes equity across too many targets).

## Output format

1. **Priority link additions** — top 10–20 specific internal links to add: source URL,
   destination URL, placement in content, and recommended anchor text.
2. **Orphan page list** — all orphan pages with priority level and recommended fix.
3. **Anchor text audit** — distribution summary; specific anchors to update.
4. **Cluster linking gaps** — which cluster pages are missing their pillar link or
   cluster cross-links.
5. **Broken internal links** — all 4xx internal links with fix recommendation.
6. **PageRank flow map** (for priority pages) — current inlink count and source authority;
   recommended additional links.

## Tool: Orphan Finder

Find pages with zero internal inlinks from a crawl export plus a URL list:

```bash
python scripts/orphan_finder.py --links inlinks.csv --urls all_urls.csv
```

> Optional. Compares a crawl's inlink edges against all indexable URLs. Requires Python 3
> (standard library only).

## Common pitfalls

- **Over-optimized anchor text** (exact-match everywhere) that reads as manipulation and helps no one.
- **Orphan pages** with no internal links pointing to them — hard for crawlers to find and slow to accumulate authority.
- **Linking everything to everything.** When every page is "important," authority flow is diluted and the signal is lost.
- **Leaning on sitewide footer/sidebar links** for relevance; in-content contextual links carry far more weight.
- **Forgetting navigation and breadcrumbs are internal links too** — they often shape crawl priority more than body links.

## Related Skills

- **site-architecture** — the hierarchy internal linking reinforces.
- **content-strategy** — topic cluster structure that internal linking implements.
- **technical-seo-audit** — broken links and orphan pages in broader context.
- **crawl-budget-management** — internal linking impacts crawl efficiency on large sites.
- **on-page-optimization** — anchor text and link placement within page content.
