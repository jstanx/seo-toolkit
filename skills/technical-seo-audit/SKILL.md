---
name: technical-seo-audit
description: >-
  Run a full technical SEO audit covering crawlability, indexation, site architecture,
  page speed, mobile usability, HTTPS, redirects, structured data, and XML sitemaps.
  Scores the site against the SEO audit rubric and produces a prioritized remediation
  roadmap. Works for any CMS and any site type. Use when the request is to audit site
  health, find technical SEO issues, diagnose ranking drops, prepare for a site
  migration, or run a comprehensive SEO health check. Trigger on: "technical SEO audit",
  "site health check", "crawl audit", "why isn't Google indexing my pages",
  "technical issues blocking rankings", "SEO audit", "fix our technical SEO",
  or "prepare for a site migration".
  Pairs with `core-web-vitals`, `schema-markup`, and `crawl-budget-management`.
metadata:
  version: 0.1.0
---

# Technical SEO Audit

This skill runs a **structured technical SEO audit** that surfaces the issues blocking
rankings, indexation, and user experience — and delivers a prioritized roadmap with
specific fixes. Technical SEO is the floor: if Google cannot crawl, render, and index
pages efficiently, no content or authority investment will reach its potential.

## When to use this skill

- Onboarding a new site or client (establish technical baseline).
- Before any content or link building investment (ensure the technical floor is solid).
- After a ranking drop (diagnose whether a technical change caused it).
- Pre- or post-site migration (verify no critical issues introduced).
- Quarterly health maintenance audits.
- Before or after a major CMS or hosting change.

## Before you start

Read `seo-foundation.md` for the technical environment (CMS, hosting, rendering, page
count, known issues). If unavailable, ask the user for the site URL, CMS, and approximate
page count before starting.

## Audit checklist

Work through these areas in order. Each subsection maps to a toolset.

---

### 1. Crawlability

**What to check:**
- **robots.txt** — is it accessible at `/robots.txt`? Are any critical sections
  inadvertently blocked? Common mistake: staging-site robots.txt deployed to production.
- **Crawl errors** — run a crawl with a site crawler. Note all 4xx (client errors),
  5xx (server errors), and soft 404s (pages returning 200 with no meaningful content).
- **Crawl depth** — are important pages reachable within 3 clicks from the homepage?
  Pages deeper than 5 clicks often get crawled infrequently or not at all.
- **Crawl traps** — infinite scroll, calendar pagination, parameter-generated URLs,
  session IDs in URLs, and faceted navigation without canonical tags can create
  millions of URLs and exhaust crawl budget.
- **Noindex tags** — scan for `<meta name="robots" content="noindex">` or
  `X-Robots-Tag: noindex` headers on pages that should be indexed. Check staging
  environments weren't deployed with noindex active.

**Tools:** a site crawler, Google Search Console (Coverage report), a site-audit tool

---

### 2. Indexation

**What to check:**
- **GSC Coverage report** — review "Excluded" URLs. Categories to investigate:
  "Crawled — currently not indexed" (thin or near-duplicate content), "Discovered —
  currently not indexed" (crawl budget or internal linking issue), "Alternate page with
  proper canonical tag" (canonical setup working correctly).
- **Index bloat** — search `site:[domain]` in Google. Unexpected large numbers suggest
  URL proliferation (parameterized URLs, duplicate content, faceted navigation leaks).
- **Duplicate content** — check canonical tags are present, correct, and self-referencing
  where appropriate. Watch for paginated content (page=2, page=3) without proper canonical
  handling (Google no longer uses rel=next/prev as a signal).
- **Orphan pages** — pages with no internal links pointing to them. Crawlers may not
  discover them; even if indexed, they accumulate no PageRank.

**Tools:** Google Search Console (Coverage), a site crawler (orphan pages via crawl +
GA4 sitemap), a site-audit tool

---

### 3. Site Architecture & URL Structure

**What to check:**
- **URL format** — lowercase, hyphens (not underscores), descriptive slugs, no special
  characters or session IDs. Consistent trailing slash usage.
- **Site hierarchy** — does the URL structure reflect the logical content hierarchy?
  (`/category/subcategory/page` is better than flat `/page-with-long-title`).
- **Redirect audit** — identify all 301/302/307 redirects. Flag:
  - Redirect chains (A→B→C — consolidate to A→C)
  - Redirect loops (circular — must be fixed)
  - 302s in place of 301s for permanent moves
  - Old redirects pointing to now-redirected destinations (chains)
- **Canonical accuracy** — every page should have a self-referencing canonical unless
  intentionally pointing to a preferred version. Check for canonical tags pointing to
  incorrect pages (CMS bugs sometimes do this).
- **Pagination** — for paginated content (/page/2, /page/3), verify handling: either
  self-canonical each page (modern approach) or use a View All page.

**Tools:** a site crawler (for redirects and canonicals) and a site-audit tool

---

### 4. HTTPS & Security

**What to check:**
- **HTTPS active** — all pages served over HTTPS, not HTTP.
- **HTTP to HTTPS redirect** — does typing http:// redirect to https://?
- **SSL certificate** — valid, not expired, covers all subdomains in use (wildcard or
  multi-domain cert).
- **Mixed content** — HTTPS pages loading HTTP resources (images, scripts, stylesheets).
  Triggers browser security warnings; Google can penalize.
- **HSTS header** — `Strict-Transport-Security` header present on HTTPS responses.

**Tools:** a site crawler (HTTPS check), an SSL checker, browser
developer tools console (mixed content warnings).

---

### 5. Core Web Vitals & Page Speed

Refer to [../../references/core-web-vitals-reference.md](../../references/core-web-vitals-reference.md)
for full thresholds, causes, and fixes.

**What to check:**
- **GSC Core Web Vitals report** — review the URL groups in "Poor" and "Needs Improvement"
  for both mobile and desktop. Address mobile first (mobile-first indexing).
- **PageSpeed Insights** — run key templates (homepage, product page, blog post,
  category page). Note LCP, INP, and CLS scores.
- **Render-blocking resources** — identify CSS/JS blocking page render. Defer
  non-critical JS; inline critical CSS.
- **Image optimization** — verify images use WebP/AVIF format, are properly sized for
  their display size, have explicit width/height attributes, and use lazy loading below
  the fold (not above).
- **Server response time (TTFB)** — under 800ms. Slow TTFB indicates hosting, caching,
  or database issues.

**Tools:** Google Search Console (CWV report), PageSpeed Insights (pagespeed.web.dev),
Chrome DevTools and a performance-testing tool.

---

### 6. Mobile SEO

**What to check:**
- **Responsive design** — single HTML, CSS adapts to screen size. No separate mobile
  subdomain (m.domain.com) unless actively maintained at parity.
- **Content parity** — mobile version has the same content as desktop. Hidden content
  on mobile may not be indexed.
- **GSC Mobile Usability report** — review and fix all flagged errors: text too small
  to read, clickable elements too close together, content wider than screen.
- **Viewport meta tag** — `<meta name="viewport" content="width=device-width,
  initial-scale=1">` present on all pages.
- **Tap target size** — interactive elements at least 48×48px with adequate spacing.

**Tools:** Google Search Console (Mobile Usability), Google's Mobile-Friendly Test,
Chrome DevTools device emulation.

---

### 7. XML Sitemaps

**What to check:**
- **Sitemap exists and is submitted** — verify via `[domain]/sitemap.xml` and in GSC
  Sitemaps report.
- **Sitemap accuracy** — should only include indexable URLs (no noindex, no 4xx/5xx,
  no redirects). Common mistake: CMS auto-generates a sitemap with every URL including
  filtered pages.
- **Sitemap freshness** — does it update automatically when new pages are published?
- **Sitemap size** — maximum 50,000 URLs or 50MB per sitemap file. Use a sitemap index
  for large sites.
- **Priority and changefreq** — these values are largely ignored by Google; do not
  inflate them thinking it helps.

**Tools:** Google Search Console (Sitemaps report), a site crawler (compare sitemap vs.
crawl to find orphan or excluded pages in sitemap).

---

### 8. Structured Data

**What to check:**
- **Schema present on key templates** — at minimum: Organization (homepage), Article
  (blog posts), BreadcrumbList (inner pages). Add Product for ecommerce, LocalBusiness
  for local, FAQPage where genuine Q&A exists.
- **Validation** — run all schema through Google Rich Results Test. Zero errors.
- **No phantom markup** — schema must describe content that is visible on the page.
  Marking up content not present on the page is a quality policy violation.
- **Entity connections** — Article schema links to Person; Person links to Organization
  via `worksFor`; Organization has `sameAs` to authoritative profiles.

See [../../references/schema-cookbook.md](../../references/schema-cookbook.md) for
ready-to-use recipes.

---

### 9. International & Hreflang (if applicable)

- If the site serves multiple languages or regions: verify hreflang is implemented
  (HTML head, sitemap, or HTTP headers), is self-referencing, symmetric (every version
  references every other), and uses valid ISO 639-1 language codes + ISO 3166-1 country
  codes.
- See **international-seo** skill for the full playbook.

---

## Scoring the audit

Apply the Technical Health dimension (0–3) from the
[../../references/seo-audit-rubric.md](../../references/seo-audit-rubric.md). Use the
detailed findings above as evidence for the score.

## Output format

Deliver a technical audit report containing:

1. **Executive summary** — overall technical health score (from rubric), top 3 critical
   issues, and the single most important action.
2. **Issue log** — each issue with: area, description, evidence (URL/screenshot/data),
   severity (Critical / High / Medium / Low), recommended fix, and effort estimate.
3. **Prioritized fix roadmap** — issues sorted by: Critical first (crawl blockers,
   noindex on key pages) → High → Medium → Low.
4. **Quick wins** — issues fixable in under 1 hour that have high impact.
5. **Tool notes** — which tools were used and any data limitations.

**Severity definitions:**
- **Critical** — actively blocking indexation, rankings, or user access. Fix immediately.
- **High** — meaningfully suppressing rankings or traffic. Fix within 30 days.
- **Medium** — losing marginal ranking/traffic. Fix within 90 days.
- **Low** — best practice; address in regular maintenance.

## Tool: Technical Health Checker

A Python script for quick technical checks (HTTPS, sitemap, robots.txt, basic headers):

```bash
python scripts/technical_health_check.py --url https://example.com
```

> Optional. See `scripts/` for the tool. Requires Python 3 and `requests` library.
> Automated crawl tools provide far more depth than a quick script.

## Tool: Sitemap Validator

Check that a sitemap lists only indexable, canonical, 200-status URLs:

```bash
python scripts/sitemap_validator.py --url https://example.com/sitemap.xml
```

> Optional. Samples sitemap URLs and flags redirects, errors, and noindexed pages.
> Requires Python 3 (standard library only).

## Template

Work through [templates/audit-worksheet.md](templates/audit-worksheet.md) — a Pass/Fail/severity checklist across all nine audit areas.

See [references/common-issues-catalog.md](references/common-issues-catalog.md) for a quick catalog of the most common technical issues, their signals, and fixes.

## Common pitfalls

- **Auditing without crawling at scale.** Hand-checking a few pages misses template-level issues that affect thousands of URLs at once.
- **Reporting 200 issues with no severity ranking.** A flat list buries the handful of problems actually suppressing rankings.
- **Confusing "indexed" with "ranking."** A page can be perfectly crawlable and indexable and still not rank — technical health is necessary, not sufficient.
- **Trusting the crawl tool's render over Googlebot's fetch.** Verify key templates with GSC URL Inspection's rendered HTML.
- **Flagging intentional directives as errors.** Check whether a noindex, canonical, or robots rule is deliberate before "fixing" it.

> Report only what you verified; mark anything inferred from a tool you could not confirm against GSC or live response headers as `(assumption)`.

## Related Skills

- **core-web-vitals** — deep playbook for LCP, INP, CLS optimization.
- **site-architecture** — URL structure, hierarchy, and crawl efficiency.
- **internal-linking** — orphan pages, PageRank flow, crawl depth.
- **javascript-seo** — JS rendering issues blocking indexation.
- **crawl-budget-management** — crawl waste and log file analysis for large sites.
- **site-migration** — redirects, URL changes, migration checklist.
- **mobile-seo** — mobile-first indexing and responsive design.
- **schema-markup** — structured data and rich results.
