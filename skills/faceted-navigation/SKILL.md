---
name: faceted-navigation
description: >-
  Solve the faceted navigation SEO challenge — decide which filter URL combinations to
  index, canonicalize, noindex, or block; manage crawl budget from filter-generated
  URLs; implement parameter handling strategy; and identify high-value facet combinations
  worth ranking. Works for any ecommerce or large catalog site. Use when the request is
  to fix faceted navigation SEO issues, stop filter pages from being indexed, handle
  URL parameters from filters, manage crawl budget on an ecommerce site, decide which
  filter combinations to index, or fix duplicate content from product filters. Trigger
  on: "faceted navigation", "filter pages SEO", "URL parameters ecommerce", "filter
  duplicate content", "product filter crawl budget", "layered navigation SEO",
  "facet indexation", "filter page canonical", or "ecommerce parameter handling".
  Pairs with `ecommerce-seo`, `crawl-budget-management`, and `technical-seo-audit`.
metadata:
  version: 0.1.0
---

# Faceted Navigation SEO

This skill resolves the **most complex technical SEO challenge in ecommerce**: faceted
navigation — the system of filters (size, color, brand, price, rating) that creates
exponentially more URLs than the site's actual product count, generating massive
duplicate content and crawl budget waste.

A medium-size ecommerce site with 10,000 products and 20 filter options can generate
millions of potential filter URL combinations. Without a clear indexation strategy,
Google wastes crawl budget on filter combinations and may fail to discover or index the
pages that actually matter.

## When to use this skill

- An ecommerce or large catalog site is generating thousands of filter/parameter URLs.
- Filtered pages are being indexed as duplicates, or crawl budget is wasted on them.
- Deciding which filter combinations to index vs. canonicalize, noindex, or block.
- Diagnosing duplicate-content or crawl problems traced to layered/faceted navigation.

## Before you start

Crawl the site and capture every URL pattern facets produce (`?color=`, `/size-10/`,
etc.), and check GSC Coverage for how many are indexed. Identify which filter
combinations have real search demand (from keyword research) — those are the only
candidates for indexing.

## The core problem

**Scale:** 10 filter dimensions with 5 options each = 5^10 = ~9.8 million possible
URL combinations (most with no products or 1–2 products).

**Duplication:** `/shoes/running/` and `/shoes/running/?color=blue` have 90%+ content
overlap. Both being indexed creates duplicate content.

**Crawl budget drain:** Googlebot has a finite crawl budget per site. Millions of thin
filter URLs force Google to deprioritize crawling new products, category pages, or blog
content — the pages with actual ranking value.

**Near-infinite crawl paths:** Some pagination + filter combinations create infinite
crawl loops (page 1 of color=blue → page 2 → page 3 → sort=price → page 1 again).

## Step 1: Audit the current state

**Identify all URL patterns that faceted navigation generates:**

1. Crawl the site with a site crawler (set max crawl depth 5–10). Identify:
   - How many URLs were found
   - What URL patterns exist (`?color=`, `?size=`, `?brand=`, `/filter/`, `/f/`, etc.)
   - Are these URLs blocking robots.txt?
   - Do they have canonical tags?
   - How many are indexed in GSC (Coverage → Indexed pages)?

2. In GSC Coverage, check "Discovered — currently not indexed" and "Crawled — currently
   not indexed" counts. A large volume here usually indicates filter URL spam.

3. Check log files (if available) for Googlebot crawl patterns. Faceted navigation
   problems show as Googlebot hitting thousands of near-identical parameter URLs.

4. Identify the parameter patterns used:
   - URL parameters: `?color=blue&size=10&brand=nike`
   - Path-based: `/shoes/running/blue/size-10/nike/`
   - Hash-based: `/shoes/running/#color=blue` (hash is not crawled — already safe)

## Step 2: Categorize each filter dimension

For each filter dimension (brand, color, size, price, rating, material, etc.), determine
the SEO indexation strategy:

**Category A: Index (high SEO value)**

Criteria: Has measurable search volume for the combination + enough products to fill
a useful page + can have unique on-page signals.

Examples:
- `/shoes/running/nike/` — "Nike running shoes" has high search volume
- `/dresses/red/` — "red dresses" has significant volume
- `/laptops/apple/macbook-air/` — brand + product line combinations

Required for indexable facets:
- Unique H1 (e.g., "Nike Running Shoes" not "Running Shoes | Brand: Nike")
- Unique title tag
- Unique meta description
- Enough products (minimum 6–8) to provide a non-thin page
- Remove or override canonical to point to self (not parent)
- Strong internal links from parent category page

**Category B: Noindex, Follow**

Criteria: No search volume for this filter combination, but the filter helps users and
the links on the page should still be followed for crawl efficiency.

- Price range filters: `/shoes/running/?price=50-100` (rarely searched by query)
- Rating filters: `/shoes/?rating=4-stars`
- Sort order variants: `/shoes/?sort=newest` or `/shoes/?sort=price-asc`
- Niche attribute combinations: `/shirts/?material=polyester&fit=relaxed`

Implementation: Add `<meta name="robots" content="noindex, follow">` in the `<head>`.
Do NOT use `disallow` in robots.txt for these — robots.txt blocks crawling entirely,
preventing link equity from flowing through the filtered page's internal links.

**Category C: Canonical to parent**

Criteria: Similar to noindex but the filter page contains nearly identical content
to the parent category and the canonical consolidates link equity effectively.

- Color variants for categories: `/shoes/running/?color=blue` → canonical to `/shoes/running/`
- Minor attribute variants

Implementation:
```html
<link rel="canonical" href="https://example.com/shoes/running/" />
```

The canonical tells Google: "This page's signals belong to /shoes/running/, not here."

**Category D: Block in robots.txt**

Criteria: Filter combinations that create infinite crawl loops OR parameter patterns
that have zero SEO value AND blocking them saves significant crawl budget.

- Pagination beyond page 3 for low-value category segments
- Combined multi-dimensional filter paths that grow without limit

Example robots.txt block:
```
# Block crawl of multi-dimensional filter combinations that create crawl traps
Disallow: /catalog/product_list/dir/
Disallow: /*?color=*&size=*&price=*
```

**Warning:** Use `disallow` conservatively. A blocked URL cannot pass link equity.
Block only truly infinite or valueless paths, not all filter pages.

## Step 3: Implementation by URL pattern type

**If filters use URL parameters (`?param=value`):**

1. For Category B (noindex): Add the noindex meta tag in the template for filtered pages.
2. For Category C (canonical): Auto-generate canonical pointing to the clean category URL.
3. For Category D (block): Add parameter patterns to robots.txt.
4. For Category A (index): Build unique template variants with unique title/H1/meta.

**If filters use clean path URLs (`/category/filter-value/`):**

Same logic applies — the URL format doesn't change the strategy, only the implementation
syntax. Clean URLs are easier to target with robots.txt Disallow rules than parameters.

**If filters use JavaScript-only state (no URL change):**

Filters that operate purely in JavaScript without changing the URL create no SEO
problems. Google cannot crawl JavaScript-only state changes.

**If filters use hash-based URLs (`/category/#color=blue`):**

Hash fragments are never crawled by Google. No action needed.

## Step 4: High-value facet page optimization

For the facets selected for indexing (Category A):

1. **Keyword research:** Confirm the facet combination has search volume (e.g., check
   monthly volume for "Nike running shoes" vs. "Adidas running shoes").

2. **Unique content signals:** Each indexed facet page needs:
   - H1 matching the query: "Nike Running Shoes"
   - Unique meta title: "Nike Running Shoes — [year] Collection | Store Name"
   - 50–100 words of introductory content specific to this brand/attribute
   - Self-referencing canonical

3. **Internal links to indexed facets:** Category pages should link to their
   high-value indexed facet pages explicitly (e.g., "Shop Nike" link from the running
   shoes category page).

4. **BreadcrumbList schema** reflecting the facet path.

## Step 5: Monitoring and validation

**After implementation, monitor:**

- **GSC Coverage** → "Excluded" count: should decrease as noindex/canonical changes
  propagate
- **GSC Coverage** → "Indexed" count: should stabilize or grow from new content pages
- **Crawl rate** (visible via GSC's crawl stats): should stabilize or improve as
  wasted crawl budget is reclaimed
- **Category page rankings:** Should improve as consolidation signals strengthen
- **Log files:** Verify Googlebot is now spending time on category and product pages,
  not filter URLs

**Timeline:** Canonical and noindex changes can take 4–12 weeks to fully process
across large catalogs. Log file monitoring is the most reliable way to see if
Googlebot has changed its crawl patterns.

## Platform-specific notes

| Platform | Faceted navigation approach |
|---|---|
| **Shopify** | Collection filters: configure via Theme customizer or Storefront Filter API; canonical managed via theme liquid |
| **WooCommerce** | Use WooCommerce SEO plugins to configure layered navigation; an SEO plugin can auto-add noindex to filtered archives |
| **Magento** | Built-in layered navigation; configure "Use in Search" and "Position" for each attribute; use Magento SEO extensions |
| **Custom** | Full control — implement all four strategies programmatically |

## Output format

1. **Faceted navigation audit** — URL patterns found; count of indexed vs. blocked vs.
   canonicalized filter pages.
2. **Filter dimension classification** — each filter dimension categorized as Index /
   Noindex / Canonical / Block with rationale.
3. **High-value facet list** — filter combinations confirmed for indexing with keyword
   volume data.
4. **Implementation plan** — specific changes needed per platform for each category.
5. **Robots.txt recommendations** — updated block rules for crawl trap prevention.
6. **Monitoring setup** — GSC alerts and crawl stats to watch post-implementation.

## Common pitfalls

- **Blocking facets in robots.txt to stop indexing.** It stops crawling but URL-only listings can still index, and link equity is trapped — use noindex/canonical instead.
- **Indexing every facet combination,** creating millions of thin near-duplicate pages.
- **Canonicalizing a high-demand facet** (e.g., "nike running shoes") away to its parent, surrendering a page that could rank.
- **Inconsistent signals** — a filtered URL that is canonicalized, noindexed, and internally linked all at once, confusing Google.
- **Treating it as one-time.** New filters and attributes ship continuously and need the same governance.

## Related Skills

- **ecommerce-seo** — overall ecommerce architecture and strategy.
- **crawl-budget-management** — broader crawl budget optimization.
- **technical-seo-audit** — faceted navigation as part of the technical audit.
- **site-architecture** — URL structure principles that inform facet URL design.
- **product-page-seo** — product page optimization after crawl budget is reclaimed.
