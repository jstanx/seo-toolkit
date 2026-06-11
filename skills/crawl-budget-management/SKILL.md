---
name: crawl-budget-management
description: >-
  Optimize crawl budget for large or complex sites — log file analysis to understand
  actual Googlebot behavior, identifying crawl waste, fixing faceted navigation leaks,
  consolidating thin pages, and ensuring important content is crawled frequently. Works
  for sites with 10,000+ pages, ecommerce sites, news sites, and any site with URL
  proliferation. Use when the request is to analyze server logs for SEO, optimize crawl
  budget, fix faceted navigation crawl issues, reduce crawl waste, speed up indexation
  of new content, audit how Google crawls the site, or investigate why important pages
  are not being crawled. Trigger on: "crawl budget", "log file analysis", "Googlebot
  crawl", "server logs for SEO", "faceted navigation crawl", "pages not being crawled",
  "crawl efficiency", or "indexation speed".
  Pairs with `faceted-navigation`, `site-architecture`, and `technical-seo-audit`.
metadata:
  version: 0.1.0
---

# Crawl Budget Management

This skill optimizes **how efficiently search engine crawlers use their crawl budget**
on the site — ensuring important pages are crawled frequently, crawl waste is eliminated,
and new content reaches the index quickly. Crawl budget management matters primarily for
large sites (10,000+ URLs), high-publish-velocity sites (news, job boards), and sites
with faceted navigation or dynamic URL generation.

For smaller sites (under 10,000 pages), Googlebot typically crawls all important content
without budget constraints — skip this skill and focus on indexation quality instead.

## When to use this skill

- Site has 10,000+ pages and important pages are slow to be indexed.
- Ecommerce site with faceted navigation generating millions of URLs.
- GSC shows large volumes of "Discovered — currently not indexed" URLs.
- Log file analysis reveals Googlebot spending time on low-value URLs.
- New content is published frequently but takes days or weeks to appear in search.
- Site has a large pagination structure (news archives, product catalogs with 100+ pages).

## Before you start

Confirm crawl budget is actually the problem before optimizing for it — for sites
under ~10,000 URLs it rarely is. Get server access logs (or a CDN log export) and the
GSC Crawl Stats report; the `log_analyzer.py` tool summarizes where Googlebot actually
spends its budget.

## Crawl budget fundamentals

**Crawl budget = crawl rate limit × crawl demand**

- **Crawl rate limit** — how fast Googlebot can crawl without overloading the server.
  Determined by server response time and server capacity. Improve with faster hosting,
  caching, and CDN.
- **Crawl demand** — Google's assessment of how often pages need to be recrawled.
  Driven by: PageRank (high-authority pages are crawled more), freshness (frequently
  updated pages), and site popularity.

**What wastes crawl budget:**
- Faceted navigation without canonical/noindex (ecommerce filter combinations)
- Paginated archives with hundreds of pages of low-value content
- URL parameter variations (session IDs, tracking parameters, sort orders)
- Internal search result pages indexed
- Thin or duplicate pages accessible at multiple URLs
- Redirect chains (each hop costs a crawl request)
- Soft 404s (pages returning 200 with "no results found" content)
- URLs in the sitemap that are already 301-redirected

## Log file analysis

Server log files are the gold standard for understanding crawl behavior. Unlike
simulated crawl tools, logs show what Googlebot actually did — which URLs it visited,
how often, and what response codes it received.

**What to look for in logs:**

1. **Crawl frequency per URL group** — are high-priority templates (product pages,
   pillar pages) crawled daily or weekly? Are low-priority pages (archive pages,
   filtered URLs) consuming the majority of crawl budget?

2. **Crawl waste URLs** — URLs Googlebot is crawling that should not be indexed:
   `/search?q=...`, `/products?color=red&size=M&sort=price`, calendar pages, etc.

3. **Uncrawled important pages** — pages in the sitemap or with internal links that
   Googlebot has not visited in 30+ days. These may never get indexed.

4. **Response code distribution** — what % of Googlebot requests return 200 vs.
   301 vs. 404 vs. 500? High 4xx/5xx rates degrade crawl efficiency and signal
   site health problems.

5. **Crawl rate trend** — is Googlebot increasing or decreasing crawl frequency over
   time? Declining crawl rate can signal site quality or server performance issues.

**Tools for log analysis:**
- a log file analyzer
- a log-monitoring + crawl tool
- an enterprise log+crawl platform
- a log + crawl tool
- a log file analyzer
- Custom analysis: parse Apache/Nginx access logs with Python (filter for Googlebot
  User-Agent, group by URL path, count hits per day)

## Faceted navigation: the #1 crawl budget killer

Faceted navigation (filter UI on ecommerce and directory sites) generates URL
combinations multiplicatively. A site with 50 colors, 10 sizes, and 5 price ranges
can theoretically generate 50 × 10 × 5 = 2,500 filter combinations per product
category — most of which are thin, near-duplicate pages.

**Strategies (from most to least aggressive):**

| Strategy | When to use | How |
|---|---|---|
| **Noindex + follow** | Filtered URLs with no unique ranking value | Add `<meta name="robots" content="noindex,follow">` to all filtered pages; links still pass equity but pages aren't indexed |
| **Canonical to category** | Filtered URLs where the category page is the preferred version | Set canonical tag on filtered URLs to point to the unfiltered category page |
| **Disallow in robots.txt** | Parameter combinations with no value to indexation at all | Block specific URL patterns (e.g., `Disallow: /*?color=*`) — use carefully; blocks crawl, not indexation |
| **AJAX filtering** | New ecommerce builds | Implement filters as JavaScript state changes that don't change the URL; the URL stays as the canonical category page |
| **Selective indexation** | Filters that represent real search demand (e.g., `/nike-running-shoes` for brand filter) | Allow specific high-value filter combinations to be indexed; noindex all others |

**Critical rule:** Never use `robots.txt` disallow as a substitute for canonical tags or
noindex on pages that should remain accessible but not indexed. Disallow prevents crawl
(and thus canonical discovery); noindex removes from index while keeping crawl path open.

## Parameter management

For URL parameters that create near-duplicate content without creating new content value:

**Note:** Google's old URL Parameters tool in Search Console has been retired — Google now
infers parameter handling algorithmically. Control parameters with the signals below
rather than a settings panel.

**Canonical tags:** On parameterized URLs, set the canonical to the clean base URL.

**robots.txt:** Only block crawl of parameters that have zero indexation value and high
volume.

## Improving crawl rate (getting important pages crawled more)

1. **Improve server response time (TTFB)** — Googlebot crawls faster on fast servers.
   Under 200ms TTFB = higher crawl rate.
2. **Submit updated sitemaps immediately** — when new content is published, ping the
   updated sitemap URL. GSC Sitemaps interface or API.
3. **Fix crawl budget waste first** — freeing budget from low-value URLs means more
   budget for high-value URLs.
4. **Improve PageRank of important pages** — internal links from high-authority pages
   to new content accelerates crawl. Getting external links to key sections helps
   the entire site.
5. **Request indexing in GSC** — URL Inspection > "Request Indexing" for specific
   high-priority new pages. Use sparingly; quota is limited.

## Output format

1. **Crawl budget assessment** — estimated crawl budget waste %; distribution of crawl
   spend by URL type.
2. **Log file analysis summary** — top 10 most-crawled URL patterns; uncrawled important
   pages; response code distribution.
3. **Faceted navigation audit** — count of indexable filter combinations; recommended
   strategy per filter type.
4. **Parameter handling recommendations** — specific URL parameters to manage.
5. **Crawl efficiency fixes** — prioritized list: which URL types to noindex/disallow
   and estimated budget recovery.
6. **Indexation improvement plan** — how to get important pages crawled faster.

## Tool: Log File Analyzer

Parse access logs and report Googlebot crawl distribution:

```bash
python scripts/log_analyzer.py --log access.log --bot Googlebot
```

> Optional. Parses Apache/Nginx combined log format. Outputs top crawled URL patterns,
> response code distribution, and crawl frequency per URL group. Requires Python 3
> (standard library only).

## Common pitfalls

- **Optimizing crawl budget on a small site** where it was never the bottleneck — effort better spent on content and links.
- **Blocking URLs in robots.txt to "save budget"** when those URLs pass internal links; robots.txt stops crawling but kills equity flow with it.
- **Letting facets and parameters generate near-infinite URLs** that drain budget before money pages are recrawled.
- **Tolerating 301 chains and soft-404s** that waste a fetch on every crawl.
- **Reasoning from a simulation instead of real logs** — only server logs show what Googlebot actually did.

## Related Skills

- **technical-seo-audit** — crawl and indexation issues in the full audit context.
- **site-architecture** — URL hierarchy and depth affecting crawl efficiency.
- **faceted-navigation** (ecommerce skill) — full ecommerce faceted navigation playbook.
- **site-migration** — migrations can dramatically impact crawl budget.
- **javascript-seo** — JS rendering delays inflate effective crawl time per page.
