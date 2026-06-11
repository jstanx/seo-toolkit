---
name: content-audit-refresh
description: >-
  Audit existing content for SEO performance, identify content decay and declining pages,
  and develop refresh strategies to recover or grow rankings. Covers the Keep / Refresh /
  Prune decision framework, content decay diagnosis, specific refresh tactics, and
  post-refresh monitoring. Works for any site and any content program. Use when the
  request is to audit existing content, refresh old articles, recover lost rankings,
  identify content to update or delete, fix declining organic traffic, improve old pages,
  or run a content audit. Trigger on: "content audit", "update old content",
  "content decay", "refresh blog posts", "recover declining pages", "prune content",
  "content consolidation", "improve existing content SEO", or "pages losing rankings".
  Pairs with `content-strategy`, `on-page-optimization`, and `algorithm-update-response`.
metadata:
  version: 0.1.0
---

# Content Audit & Refresh

This skill audits existing content for SEO performance and builds a **systematic refresh
strategy** to recover, improve, or remove underperforming pages. Content refresh is one
of the highest-ROI SEO activities: refreshed pages retain existing backlinks and domain
authority while gaining the ranking benefit of updated, improved content — often
recovering or exceeding a page's former traffic for a fraction of the effort of creating
something new.

## When to use this skill

- Organic traffic has declined site-wide or on a specific section.
- A Google core update has suppressed a set of pages.
- The content program is 12+ months old and hasn't been systematically maintained.
- There are pages with thin, outdated, or duplicate content that may be suppressing the
  domain's overall quality signals.
- Before investing in new content creation (auditing what exists first is more efficient).
- The site has hundreds of pages but only a fraction generate organic traffic.

## Before you start

Pull 12 months of GSC (clicks, impressions, position by URL) and GA4 (sessions,
conversions by landing page), plus a crawl for word count and last-modified date. Merge
into one sheet keyed by URL. Then diagnose *why* a page declined — algorithm update,
competitor, intent shift, or technical — before deciding to refresh, prune, or
consolidate.

## The audit process

### Step 1: Export the content inventory

Pull a complete list of all indexed URLs with their organic performance data.

**From GA4 (organic segment):**
- All landing pages + organic sessions (last 12 months)
- Organic conversions per landing page

**From Google Search Console:**
- All indexed URLs (Coverage > All submitted pages)
- Clicks, impressions, CTR, average position per URL (last 12 months)
- Filter by page to identify the top performing and the non-performing

**From a crawl tool (a site crawler):**
- All crawlable URLs
- Word count per page
- Last modified date
- Internal links per URL (inlink count)

**Merge these into a single spreadsheet** by URL. Each row = one page. Columns: URL,
word count, organic sessions (12mo), clicks (GSC), impressions (GSC), average position,
backlinks (a backlink tool), last updated date.

### Step 2: Classify each page — Keep / Refresh / Prune

**Keep:** Pages that are performing well (traffic, conversions, rankings) and are
current and accurate. Monitor but do not touch.

**Refresh:** Pages that:
- Previously ranked or got traffic but have declined (content decay)
- Rank in position 4–20 but not yet achieving target position
- Have thin content that could be significantly expanded
- Have outdated statistics, screenshots, or references
- Are well-linked (good backlink profile) but underperforming
- Have been outranked by a competitor who recently updated their version

**Prune:** Pages that:
- Have zero organic traffic in 12 months AND zero conversions AND no backlinks
- Are near-duplicate with a stronger page on the same topic
- Are outdated and the topic is no longer relevant to the business
- Are thin (under 300 words), generic, and provide no information gain

**Consolidate:** Pages that are fragmenting a topic into too-small pieces. Two thin
articles on closely related topics → merge into one comprehensive piece with 301
redirect from the weaker URL to the stronger.

### Step 3: Prioritize the refresh list

Score refresh candidates:

| Factor | Score (1–5) | Weight |
|---|---|---|
| Traffic decay (how much traffic lost vs. peak) | 5 = large drop | High |
| Backlink equity (links = ranking potential) | 5 = many links | High |
| Business value (would ranking mean revenue?) | 5 = high value | High |
| Refresh effort (how much work to improve) | 5 = easy refresh | Medium |
| Keyword opportunity (volume + difficulty) | 5 = good opportunity | Medium |

Highest total score = first to refresh.

### Step 4: Diagnose why each page is underperforming

Before refreshing, understand why it lost rankings:

**Check 1: Was there a Google algorithm update around the time of decline?**
Cross-reference the traffic decline date with Google algorithm update history
(a SERP-volatility tracker). If a core update caused the drop, the fix
is content quality, not just updates.

**Check 2: Did competitors publish better content?**
Compare the page to the current top 3 results. If competitors have more depth, more
original insights, better formatting, or more recent data, the refresh needs to match
or exceed their quality bar.

**Check 3: Has search intent shifted?**
Run a fresh SERP analysis. If the dominant content format has changed (e.g., was blog
posts, now comparison pages), the page may need to be restructured, not just updated.

**Check 4: Are there technical issues?**
Check GSC for manual actions, indexation issues, or CWV regressions on the page. Fix
technical issues before refreshing content.

## Refresh tactics

Apply the tactics relevant to why the page is underperforming:

**For outdated content:**
- Update all statistics and data points to current, recent sources.
- Replace outdated screenshots and examples.
- Update tool/software references to current versions.
- Add a "Last updated: [date]" notice prominently on the page.
- Update the `dateModified` in Article schema.

**For shallow content:**
- Add 3–5 sections covering subtopics the current version skips.
- Expand the FAQ section with current People Also Ask questions.
- Add original examples, case studies, or data from the business's experience.
- Increase depth to match or exceed the current top-3 benchmark word count.

**For content with poor SERP feature presence:**
- Add a direct 40–60 word answer immediately after the primary question H2 (featured
  snippet targeting).
- Add a comparison table for "best X" queries.
- Add numbered steps for "how to" queries.
- Add FAQPage schema markup.

**For content losing E-E-A-T signals:**
- Update the author bio to reflect current credentials.
- Add firsthand experience signals (specific examples, testing data, personal results).
- Add outbound citations to current authoritative sources.
- Add expert quotes or perspectives if appropriate.

**For content with intent mismatch:**
- If the intent has shifted, restructure the page to match the current dominant format.
- This may require a significant rewrite, not just updates.

## Pruning approach

Before removing content, verify:
1. The page has truly zero organic value (no traffic, no conversions, no backlinks).
2. No other important pages link to it (check internal links).
3. There is no ranking potential (keywords it targets have volume and the page has a
   realistic chance of ranking with improvement).

**How to prune:**
- Pages with zero value: `noindex` (preferred) or delete + 301 redirect to the most
  relevant page.
- Near-duplicates: consolidate with a 301 redirect from the weaker to the stronger URL.
- Pages with backlinks: redirect to the best match, never delete without redirecting.

**The pruning dividend:** Removing thin, low-quality pages can improve a domain's
overall quality signal and lift rankings of the remaining pages. This is especially
true after Google core updates that penalized thin content at scale.

## Post-refresh monitoring

After refreshing a page:
- Monitor its ranking position weekly for 6–8 weeks.
- Check GSC for impression changes (leading indicator of re-ranking).
- If rankings don't improve within 60 days, investigate whether there is a more
  fundamental issue (authority gap, intent mismatch, technical issue).
- Track monthly organic sessions to the page.
- Update `seo-foundation.md` with any new ranking or traffic data.

## Output format

1. **Content audit spreadsheet** — all pages classified as Keep/Refresh/Prune with
   supporting metrics.
2. **Prioritized refresh list** — top 20–30 pages to refresh, scored and sorted.
3. **Prune list** — pages recommended for removal/consolidation with rationale.
4. **Consolidation map** — near-duplicates to merge with suggested 301 redirect plan.
5. **Refresh briefs** — for each priority refresh page: what to add, update, and fix.
6. **Monitoring plan** — how to track refresh impact over the next 60–90 days.

## Common pitfalls

- **Bumping the publish date without materially improving the content.** Google detects cosmetic freshness; it earns nothing.
- **Pruning pages that have backlinks or convert** just because traffic is low — check equity and conversions before deleting.
- **Refreshing pages whose decline was intent shift or a technical fault;** rewriting copy won't fix the real cause.
- **Consolidating without 301-redirecting the retired URL,** dropping its accumulated equity.
- **Expecting instant recovery.** Refreshed pages take weeks to re-rank, and core-update recovery can take a full cycle.

## Related Skills

- **content-strategy** — integrates refresh planning into the overall content roadmap.
- **content-briefs** — create a refresh brief for each priority page.
- **on-page-optimization** — apply on-page improvements as part of each refresh.
- **eeat-optimization** — E-E-A-T improvements to apply during refresh.
- **algorithm-update-response** — specific guidance when a core update caused the decay.
- **seo-competitive-analysis** — competitor analysis to understand what refreshed
  content needs to beat.
