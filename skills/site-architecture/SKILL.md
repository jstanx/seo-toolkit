---
name: site-architecture
description: >-
  Design and optimize site architecture — URL structure, navigation hierarchy, crawl
  depth, breadcrumbs, category structure, and the logical organization of pages for both
  users and search engines. Covers new site architecture planning, existing site
  restructuring, and flattening deep page hierarchies. Works for any site type. Use when
  the request is to plan site structure, improve URL structure, reduce crawl depth,
  organize navigation, restructure categories, improve breadcrumbs, or prepare a site
  architecture for a new build or redesign. Trigger on: "site architecture", "URL
  structure", "how should we organize our site", "improve navigation structure",
  "crawl depth issues", "redesign site structure", "category structure",
  or "information architecture for SEO".
  Pairs with `internal-linking`, `crawl-budget-management`, and `ecommerce-seo`.
metadata:
  version: 0.1.0
---

# Site Architecture

This skill designs and optimizes **site structure for SEO and usability** — organizing
pages in a clear hierarchy that search engines can crawl efficiently and users can
navigate intuitively. Good architecture accelerates ranking by ensuring link equity flows
to important pages, keeps important content within crawl reach, and signals topic
relationships to search engines.

## When to use this skill

- Planning a new website or major redesign (build the architecture right from the start).
- Existing site has important pages buried deep (3+ clicks from homepage).
- Crawl audit reveals orphan pages, poor crawl coverage, or crawl budget waste.
- Category structure is unclear or inconsistent.
- Internal link audit shows PageRank not flowing to high-priority pages.
- Adding a major new content section, product line, or service area.

## Before you start

Crawl the site and map current depth (clicks from the homepage) and URL structure
before proposing changes. Read `seo-foundation.md` for the priority pages and templates,
and know which URLs drive traffic or revenue today — so a restructure preserves them
rather than breaking them.

## Principles of SEO-optimal architecture

**Shallow hierarchy:**
Important pages should be reachable within 3 clicks from the homepage. Pages deeper
than 5 clicks get crawled less frequently and accumulate less PageRank. Aim for a flat
architecture where possible, especially for high-priority content.

**Logical hierarchy:**
URL paths should mirror the content hierarchy:
- `/blog/category/post-name` — good
- `/blog/post-name` — also good for flat archives
- `/p/1234/post-with-long-title-including-date-and-category` — avoid

**Consistent structure per content type:**
Each content type (products, blog posts, landing pages, services) should follow the
same URL pattern. Mixing structures creates confusion and makes canonical management
harder.

**Crawlable navigation:**
Main navigation links are present on every page and link to your most important sections.
Mega-menus and JavaScript-dependent navigation can hide links from crawlers if not
implemented carefully. Verify with a site crawler that nav links are in the HTML source.

## URL structure guidelines

| Element | Rule | Example |
|---|---|---|
| **Case** | All lowercase | `/seo-guide` not `/SEO-Guide` |
| **Word separator** | Hyphens, not underscores | `/on-page-seo` not `/on_page_seo` |
| **Trailing slash** | Choose one convention and stick with it | `/blog/` or `/blog` — not both |
| **Length** | Shorter is generally better; include the primary keyword | `/keyword-research` not `/blog/2021/04/01/how-to-do-keyword-research-for-seo` |
| **Special characters** | Avoid: `?`, `#`, `%`, spaces (encode as `%20`), and language-specific characters if targeting English | |
| **Depth** | Maximize important pages at depth 2–3 | `/services/seo-consulting` not `/services/consulting/digital/seo/services` |
| **Stop words** | Omit articles (a, the, and) from slugs where the meaning is preserved | `/best-seo-tools` not `/the-best-seo-tools` |

## Site hierarchy models

**Flat architecture** (best for content-heavy sites):
```
Homepage
├── Blog
│   ├── Post 1
│   ├── Post 2
│   └── Category Page (optional)
├── Services
│   ├── Service 1
│   └── Service 2
└── About / Contact
```

**Hub and spoke** (best for topic cluster content):
```
Homepage
├── Topic Pillar Page (Hub)
│   ├── Supporting Article 1
│   ├── Supporting Article 2
│   └── Supporting Article 3
├── Topic Pillar Page 2
│   └── ...
```

**Deep hierarchy** (acceptable for large ecommerce):
```
Homepage
├── Category
│   ├── Subcategory
│   │   ├── Product 1
│   │   └── Product 2
│   └── Subcategory 2
```
For deep ecommerce sites, ensure category and subcategory pages are internally linked
from the homepage and have sufficient content to rank independently.

## Breadcrumbs

Breadcrumbs serve three SEO functions:
1. Replace the URL path in SERPs with a cleaner display path (via BreadcrumbList schema)
2. Create internal links from every page to its parent hierarchy
3. Signal content hierarchy to crawlers

**Implementation requirements:**
- Present on every inner page (not homepage)
- Reflect the true page hierarchy (`Home > Category > Subcategory > Page`)
- Implement BreadcrumbList schema on every breadcrumb (see schema cookbook)
- Link each breadcrumb segment to the corresponding parent URL

**Common mistake:** Breadcrumb schema showing a different path than the actual URL
hierarchy. Keep schema, HTML, and URL structure consistent.

## Crawl depth audit and remediation

**Step 1: Identify deep pages**
Run a full site crawl in a site crawler. Export the "Crawl Depth" report. Flag all pages
at depth 4+ that are intended to be indexed and ranked.

**Step 2: Prioritize which deep pages matter**
Cross-reference deep pages with:
- Organic traffic (GA4): high-traffic deep pages are the priority.
- Target keywords: pages targeting valuable keywords but hard to reach.
- Conversion value: product or landing pages buried in the hierarchy.

**Step 3: Bring deep pages closer**
Options (use the one that fits the architecture):
- Add a link to the page from a shallower parent page or from the homepage.
- Add a link in the site navigation or a featured section.
- Add a link from a high-traffic page in the same topic cluster.
- Restructure: if many important pages are consistently at depth 4+, restructure the
  category hierarchy.

**Step 4: Reduce URL bloat**
Pages that should not be indexed (thin pages, filtered views, search result pages) add
depth and waste crawl budget. Apply `noindex` or `disallow` to types like:
- `/search?q=...` (internal search results)
- `/products?color=red&size=M` (filter combinations without canonical)
- `/tag/...` pages with fewer than 3–5 quality posts (low-value tag archives)

## Navigation audit

Review main navigation, footer navigation, and sidebar navigation for:
- Links to all top-level content sections (should be in main nav)
- Links to key category pages (should be in footer or sub-nav)
- JavaScript-only navigation (risk: crawlers may not execute; verify with Google's
  URL Inspection tool that nav links appear in the rendered HTML)
- Nofollow tags on internal nav links (unnecessary; remove them)

## Output format

For architecture design or redesign:
1. **Proposed sitemap** — visual hierarchy of top 3 levels for the site.
2. **URL structure convention** — rules for each content type.
3. **Breadcrumb structure** — per page template.
4. **Crawl depth audit** — current depth distribution; list of pages to bring shallower.
5. **Navigation structure** — recommended nav items and hierarchy.
6. **Migration considerations** — if restructuring an existing site, redirect requirements
   (see **site-migration** skill).

## Common pitfalls

- **Restructuring URLs without 301 redirects,** discarding accumulated ranking equity overnight.
- **Burying money pages 5+ clicks deep** where crawlers and users rarely reach them.
- **Designing around the org chart or CMS defaults** instead of user tasks and topic relationships.
- **Navigation only humans can use** (JS megamenus with no crawlable `<a href>`), leaving sections undiscoverable.
- **Mistaking sitemap.xml for architecture.** A sitemap aids discovery but does not pass internal authority or create hierarchy.

## Related Skills

- **technical-seo-audit** — full technical health review including architecture.
- **internal-linking** — PageRank flow and link equity distribution.
- **site-migration** — URL changes and redirect management.
- **crawl-budget-management** — crawl efficiency for large sites.
- **schema-markup** — BreadcrumbList schema implementation.
- **content-strategy** — topic cluster architecture that drives content hierarchy.
