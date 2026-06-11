# Faceted & Parameter URL Patterns — Quick Reference

How to handle the URL patterns an ecommerce site generates. The decision per pattern is
always one of: **index**, **canonical** to parent, **noindex,follow**, or **block**. Full
strategy lives in the `faceted-navigation` skill; this is the at-a-glance map.

## Decision by pattern

| URL pattern | Example | Default handling | Why |
|---|---|---|---|
| Single high-demand facet | `/shoes/running/nike/` | **Index** (unique title/H1/content, self-canonical) | Real search demand ("nike running shoes") |
| Single low-demand facet | `/shoes/running/?color=blue` | **Canonical → /shoes/running/** | Near-duplicate of the category |
| Multi-facet combo | `/shoes/?color=blue&size=10&brand=nike` | **noindex,follow** | Thin, near-infinite combinations |
| Sort order | `/shoes/?sort=price-asc` | **Canonical → unsorted** | Same products, different order |
| Price range | `/shoes/?price=50-100` | **noindex,follow** | Rarely searched; many combinations |
| Pagination | `/shoes/?page=2` | **Self-canonical** (or canonical→p1) | Don't block; let Google reach deep products |
| Internal search results | `/search?q=...` | **noindex** (often `Disallow`) | No SEO value; crawl trap |
| Session / tracking params | `/p/123?sessionid=…` | **Canonical → clean URL** + ignore | Pure duplicates |
| Infinite crawl combos | `/cat/dir/asc/page/…/` | **Disallow in robots.txt** | Crawl trap, zero value |

## Rules that prevent self-inflicted damage
- **Don't `Disallow` a URL you also want consolidated.** robots.txt blocks crawling, so
  Google never sees the `canonical`/`noindex` on it — and the URL can still appear
  URL-only in the index. Use `noindex`/`canonical` for consolidation; reserve `Disallow`
  for true crawl traps that pass no internal equity you care about.
- **`noindex,follow`, not `noindex,nofollow`** on facets — you still want link equity to
  flow through to products.
- **Index a facet only if** it has real search demand *and* a unique title/H1/intro *and*
  enough products to not be thin.
- **Pagination:** never block it; products on page 2+ must stay discoverable.

## Variant URLs (color/size of one product)
- One product, many variant URLs → **canonical all variants to the primary product URL**,
  or use a single URL with JS-driven variant selection (no new URL per variant).
- Only give a variant its own indexable URL if it has genuinely distinct demand and content.

## Validate after changes
Watch GSC Coverage ("Excluded" should rise as you noindex/canonical; "Indexed" stabilizes),
and confirm with server logs that Googlebot stops hammering filter URLs (see the
`log_analyzer.py` tool in crawl-budget-management).
