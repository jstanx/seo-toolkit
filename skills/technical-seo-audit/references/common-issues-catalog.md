# Common Technical SEO Issues — Catalog

A quick-reference catalog of the technical issues that most often suppress rankings, with
the signal that reveals each and the fix. Use it alongside the audit worksheet to turn
findings into a fix list fast.

| Issue | How it shows up | Severity | Fix |
|---|---|---|---|
| **Staging robots.txt in production** | `Disallow: /` live; traffic collapses | Critical | Deploy the correct production robots.txt; request recrawl |
| **noindex on key templates** | GSC "Excluded by noindex"; pages vanish | Critical | Remove the tag from templates that should rank |
| **Index bloat from facets/params** | `site:` count ≫ real pages; "Crawled — not indexed" rising | Critical/High | Canonical + noindex filters (see faceted-navigation) |
| **Soft 404s** | 200 status on empty/"no results" pages | High | Return real 404/410, or add content; remove from sitemap |
| **Redirect chains** | A→B→C in crawl | High/Med | Collapse to A→C; update internal links |
| **Canonical pointing to wrong URL** | Google's chosen canonical ≠ declared (URL Inspection) | High | Fix the CMS canonical logic |
| **Mixed content** | HTTPS page loads HTTP assets; console warnings | High | Serve all assets over HTTPS |
| **Blocked JS/CSS in robots.txt** | Rendered HTML blank in URL Inspection | High | Allow crawl of render-critical assets |
| **LCP image lazy-loaded** | PSI flags LCP; hero has `loading="lazy"` | High | Remove lazy-load from the LCP element; preload it |
| **Duplicate/manufacturer content** | Same text across many URLs | High (ecommerce) | Unique copy on priority pages; canonical variants |
| **Orphan pages** | In sitemap/GA4 but 0 inlinks in crawl | Medium | Add contextual internal links (see internal-linking) |
| **Sitemap includes non-canonical URLs** | Sitemap vs crawl diff; redirected/noindexed URLs listed | Medium | Emit only indexable, canonical, 200 URLs |
| **Thin tag/archive pages** | Many low-value `/tag/` pages indexed | Medium | noindex or consolidate |
| **Slow TTFB** | Server response > ~800ms | Medium | Caching, CDN, hosting tier |
| **Missing/incorrect hreflang** | GSC International Targeting errors | Medium (intl) | Self-referential, bidirectional, valid codes |
| **HTTP not redirecting to HTTPS** | http:// loads without redirect | Medium | 301 all HTTP → HTTPS |
| **Inconsistent trailing slash** | `/x` and `/x/` both 200 | Low/Med | Pick one; 301 the other |

## Triage order
1. **Crawl/index blockers** (robots, noindex, blocked assets) — nothing else matters until
   Google can crawl, render, and index.
2. **Duplication / index bloat** — wastes crawl budget and dilutes signals.
3. **Speed / CWV** — tiebreaker among relevant results.
4. **Polish** (trailing slashes, minor redirects) — maintenance.

Always confirm a finding against GSC or live response headers before reporting it as fact;
tag anything inferred as `(assumption)`.
