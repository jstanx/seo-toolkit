---
name: search-console-mastery
description: >-
  Master Google Search Console for advanced SEO analysis — Performance report deep
  dives, Coverage diagnosis, URL Inspection, Core Web Vitals monitoring, Search Console
  Insights, GSC API usage, keyword cannibalization detection, click-through rate
  optimization via GSC data, and GSC-based content opportunity identification. Use when
  the request is to analyze GSC data, diagnose indexation issues, find keyword
  opportunities in GSC, analyze CTR data, investigate coverage errors, use the URL
  Inspector, analyze CWV in GSC, or get more out of Google Search Console. Trigger on:
  "Google Search Console", "GSC analysis", "Search Console", "GSC Coverage report",
  "GSC Performance report", "URL Inspection tool", "GSC crawl errors", "GSC CWV",
  "GSC CTR analysis", or "Search Console keyword data".
  Pairs with `seo-tracking-setup`, `content-audit-refresh`, and `on-page-optimization`.
metadata:
  version: 0.1.0
---

# Search Console Mastery

This skill extracts maximum intelligence from **Google Search Console** — going beyond
the basic overview to perform advanced Performance analysis, Coverage diagnosis, CTR
optimization, and content opportunity identification. GSC is the only data source with
direct Google-sourced impression, click, position, and indexation data.

## When to use this skill

- Mining GSC for keyword, CTR, and content-gap opportunities.
- Diagnosing indexation/coverage problems or a traffic change.
- Auditing Core Web Vitals or using URL Inspection on specific pages.
- Extracting GSC data beyond the 1,000-row UI limit for analysis.

## Before you start

Have GSC verified (ideally as a Domain property) with at least a few weeks of data.
Set the date range to the full 12 months for trend work — the default 3-month view is
usually too short to see what matters.

## The five GSC analysis workflows

### Workflow 1: Performance report — keyword and page analysis

**Access:** Performance → Search results

**Date range:** Always use at least 28 days (minimum) and ideally 12 months for trend
analysis. The default 3-month view is often too short for meaningful analysis.

**The four GSC metrics:**
- **Clicks:** Actual clicks from Search to the site. The most direct traffic metric.
- **Impressions:** Times a URL appeared in search results (visible or not — includes
  results that appeared in pages a user didn't scroll to). Useful as share of voice.
- **CTR:** Clicks / Impressions. Low CTR with high impressions = title/meta issue or
  SERP feature capturing clicks.
- **Average Position:** The average position the URL appeared at (when it got impressions).
  Not a substitute for dedicated rank tracking — it's an average across many queries.

**Key analyses:**

**Analysis 1: Find high-impression, low-CTR keywords**
Filter: Sort by Impressions descending; review CTR column.
Queries with 1,000+ impressions and under 2% CTR in position 1–5 are wasted visibility.
Fix: improve title tag and meta description for the ranking page.

**Analysis 2: Find position 4–20 keyword opportunities**
Filter: Average Position between 4 and 20.
These pages rank but don't command top-3 clicks. They are the highest-ROI optimization
targets — a small improvement from position 6 to position 3 doubles expected CTR.
Action: run content audit and optimization on the ranking page.

**Analysis 3: Find queries triggering the wrong page**
Filter by a target keyword; look at which URLs are getting impressions.
If multiple pages share impressions for the same query, this indicates keyword
cannibalization. Fix: consolidate pages or adjust internal linking to signal the
preferred page.

**Analysis 4: GSC keyword mining**
Export all queries (or filtered by topic) and compare against existing content.
Queries with impressions but no dedicated page on the site = content gap.
Queries with clicks but no conversion-focused page = funnel gap.

**Analysis 5: Pages trending down**
Date comparison: compare last 90 days to previous 90 days.
Pages with 30%+ decline in clicks are content decay candidates. Send to
**content-audit-refresh** workflow.

**Dimension combinations:**
- Queries + Pages combined: see which queries a page gets impressions for vs. which
  it gets clicks for. Queries with impressions but no clicks = SERP feature competition.
- Country + Queries: which countries are generating impressions for which queries?
  Useful for international SEO.
- Device + Queries: mobile vs. desktop CTR differences reveal mobile-specific
  title/meta optimization opportunities.

### Workflow 2: Coverage report — indexation diagnosis

**Access:** Indexing → Pages

**Status categories:**

| Category | Meaning | Action |
|---|---|---|
| **Indexed** | Google has indexed the page | Monitor; review for quality |
| **Not indexed — Crawled, currently not indexed** | Google crawled but chose not to index | Quality issue; review page quality |
| **Not indexed — Discovered, currently not indexed** | Google knows it exists but hasn't crawled | Crawl budget or priority issue |
| **Excluded — Noindex tag** | Page is intentionally noindexed | Verify it's intentional |
| **Excluded — Canonical (duplicate, different canonical)** | Google chose a different canonical | Verify the canonical is correct |
| **Excluded — Soft 404** | Page returns 200 but Google treats as 404 | Add content or redirect |
| **Not found (404)** | Page doesn't exist | Redirect if it had value |
| **Redirect** | Page is a redirect | Verify destination is correct |

**Key coverage diagnoses:**

**"Crawled, currently not indexed"** is the most actionable coverage issue.
- Google crawled the page but decided it wasn't worth indexing.
- Usually means: thin content, near-duplicate content, low E-E-A-T, or poor quality.
- Fix: improve page quality significantly, or noindex the page and consolidate it.

**"Discovered, currently not indexed" spike** = crawl budget problem.
- Google knows pages exist but hasn't crawled them yet.
- Fix: improve crawl budget efficiency (remove low-value pages from crawl, fix
  crawl traps, improve internal linking to priority pages).

**"Duplicate without user-selected canonical"** = accidental duplication.
- Google has found near-identical pages and chosen one. If it chose incorrectly,
  add explicit canonical tags.

**Use URL Inspection** (see Workflow 4) on specific URLs from the Coverage report
to diagnose exactly what Google knows about that URL.

### Workflow 3: Core Web Vitals report

**Access:** Experience → Core Web Vitals

**What the report shows:**
- URLs classified as "Good", "Needs Improvement", or "Poor" by metric (LCP, INP, CLS)
- Trend over time (are vitals improving or degrading?)
- Field data from real Chrome users (CrUX dataset) — different from lab tests in
  PageSpeed Insights

**CWV diagnosis workflow:**

1. Check the "Poor URLs" report first. These are the highest-priority — they are
   definitively below Google's threshold.
2. Click any "Poor" URL group to see the example pages Google has data for.
3. Cross-reference with PSI (PageSpeed Insights) for LCP, INP, and CLS diagnostics.
4. Refer to **core-web-vitals** skill for metric-specific remediation.
5. After fixing: use the "Validate Fix" button in GSC to request re-evaluation.

**Note:** GSC CWV data uses a 28-day rolling window from field data. Changes take
4–6 weeks to fully reflect in the CWV report.

### Workflow 4: URL Inspection tool

**Access:** Search bar at top of GSC → type or paste URL → inspect

**What URL Inspection tells you:**

| Field | What it means |
|---|---|
| **Indexing status** | Is this URL indexed? If not, why? |
| **Google's canonical** | Which URL Google considers the canonical (may differ from declared) |
| **Last crawl date** | When Google last crawled this URL |
| **User-declared canonical** | The canonical tag on the page |
| **Crawl allowed?** | Is robots.txt blocking this URL? |
| **Indexing allowed?** | Is there a noindex tag? |
| **Page fetch** | The actual rendered HTML Google sees |

**Key uses:**
- Diagnose why a specific page isn't indexed: check all fields systematically.
- Verify that a canonical change was picked up by Google.
- Compare "Google's canonical" vs. "user-declared canonical" — if they differ,
  Google disagrees with the declared canonical.
- Check if a recently published page has been discovered and crawled.

**"Test Live URL":** Tests the current live version of the URL. Use after making
changes to confirm Google can now access and render the updated page.

**"Request Indexing":** Asks Google to re-crawl the URL sooner. Use after:
- Publishing new high-priority content
- Fixing a critical SEO issue on a page
- Changing a canonical tag
Limit: 10–12 requests per day.

### Workflow 5: Advanced filtering and data export

**Filtering combinations for advanced insights:**

**CTR comparison by page type:**
Add a URL filter (`Page contains /blog/`) to see CTR performance for a specific
section. Compare blog vs. category vs. landing pages to identify which content type
needs title/meta improvement.

**Branded vs. non-branded keyword split:**
Use query filter (`Query does not contain [brand name]`) to see non-branded organic
performance — a cleaner view of SEO's impact excluding brand search.

**Device performance split:**
Switch the dimension to "Device" to see how mobile vs. desktop clicks and CTR differ.
If mobile CTR is significantly lower, mobile title tag optimization may be needed.

**GSC API for large datasets:**
The GSC UI shows maximum 1,000 rows. For larger datasets:
- Use the Google Search Console API via Python, Google Colab, or Looker Studio.
- Third-party tools: third-party tools pull full GSC datasets.
- Looker Studio: connect GSC as a data source and build custom reports without
  the 1,000-row limit.

## GSC monitoring cadences

| Check | Frequency | What to look for |
|---|---|---|
| Performance → Clicks trend | Weekly | Any unexplained drops >20% |
| Coverage → Errors | Weekly | New errors appearing |
| Coverage → Excluded count | Monthly | Unusual increases |
| CWV → Poor URLs | Monthly | Any regressions |
| Sitemaps status | Monthly | Processing errors |
| Manual Actions | On email alert | Any manual action applied |
| Security Issues | On email alert | Any security issue detected |

## Output format

1. **Performance analysis report** — top opportunities by category: low-CTR, position
   4–20 targets, declining pages, cannibalization flags.
2. **Coverage diagnosis** — classification of all coverage issues with specific fix
   per URL pattern.
3. **CWV summary** — Poor and Needs Improvement URL count; top pages to fix.
4. **URL Inspection findings** — diagnosis of specific URLs investigated.
5. **GSC opportunity list** — keywords with impressions but no dedicated pages (content
   gaps); queries with high volume/low-CTR (title optimization candidates).

## Common pitfalls

- **Reading "average position" as a rank tracker.** It is an average across many queries and impressions, not a keyword's true rank.
- **Comparing date ranges that span a seasonal shift** and mistaking seasonality for a change you caused.
- **Stopping at the 1,000-row UI export** and missing the long tail; use the API or Looker Studio for full data.
- **Ignoring "crawled — currently not indexed,"** usually a content-quality signal, not a technical bug.
- **Re-requesting indexing repeatedly** instead of fixing the reason a page isn't indexed.

## Related Skills

- **seo-tracking-setup** — GSC setup as part of the full measurement stack.
- **seo-reporting-roi** — building GSC data into stakeholder reports.
- **content-audit-refresh** — using GSC declining data to prioritize refreshes.
- **technical-seo-audit** — GSC Coverage and CWV data in the technical audit.
- **core-web-vitals** — remediating CWV issues identified in GSC.
- **on-page-optimization** — using GSC CTR data to optimize titles and metas.
