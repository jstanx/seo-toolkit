---
name: seo-reporting-roi
description: >-
  Build SEO reports and calculate ROI — stakeholder reporting cadence, SEO dashboard
  design, organic attribution, SEO ROI calculation, executive SEO reporting, monthly
  SEO performance reports, and business case development for SEO investment. Use when
  the request is to build an SEO report, calculate SEO ROI, create a monthly SEO
  report, design an SEO dashboard, report SEO results to stakeholders, show the business
  value of SEO, or build the business case for SEO investment. Trigger on: "SEO report",
  "SEO ROI", "SEO dashboard", "SEO performance report", "monthly SEO report",
  "executive SEO report", "SEO business case", "SEO attribution", "organic revenue",
  or "demonstrate SEO value".
  Pairs with `seo-tracking-setup`, `search-console-mastery`, and `enterprise-seo`.
metadata:
  version: 0.1.0
---

# SEO Reporting & ROI

This skill builds **SEO reports and business cases** — translating SEO metrics into
business outcomes, demonstrating ROI to stakeholders, and establishing a reporting
cadence that keeps SEO visible as a strategic investment. The goal is to report not
what happened to keywords, but what SEO contributed to business growth.

See [../../references/seo-kpi-reference.md](../../references/seo-kpi-reference.md) for
the full KPI hierarchy, reporting cadences, and ROI formula.

## When to use this skill

- Building a monthly or executive SEO report.
- Calculating SEO ROI or organic-attributed revenue.
- Making the business case for SEO investment.
- Translating SEO metrics into outcomes stakeholders actually care about.

## Before you start

Confirm the measurement stack is in place and trustworthy (see `seo-tracking-setup`)
before reporting from it. Know the audience — practitioners want keyword and technical
detail; executives want revenue, leads, and ROI — and report accordingly.

## The reporting hierarchy

**Wrong approach:** Reporting keyword rankings and domain authority to business
stakeholders. These are useful for SEO practitioners, not executives.

**Right approach:** Translating SEO activity into business outcomes:
- Organic traffic → leads, revenue, and pipeline
- Ranking improvements → estimated revenue opportunity
- Technical fixes → quantified impact (traffic recovered, pages indexed)
- Link building → domain authority trend and competitive standing

## Monthly SEO performance report

A monthly report for the team and SEO-literate stakeholders.

**Section 1: Executive summary (1 paragraph)**
- What changed this month vs. last month
- The one headline result (traffic up 18% YoY; recovered [X] pages from the May update)
- Any significant events (algorithm update, migration, technical fix)

**Section 2: Traffic and visibility**
| Metric | This month | Last month | Change | vs. same month last year |
|---|---|---|---|---|
| Organic sessions | | | | |
| Organic-assisted conversions | | | | |
| Organic-attributed revenue/leads | | | | |
| GSC clicks | | | | |
| GSC impressions | | | | |
| Average CTR | | | | |
| Indexed page count | | | | |

**Section 3: Keyword performance**
- Tier 1 keywords: current positions; movements
- Notable wins: pages that moved into top 3
- Notable losses: pages that dropped 5+ positions (with investigation note)
- New first-page rankings this month

**Section 4: Technical SEO**
- GSC Coverage: indexed count, error count, changes from last month
- Core Web Vitals: Good/Needs Improvement/Poor distribution
- Any technical issues found and resolved

**Section 5: Content performance**
- Top 5 organic landing pages by traffic
- New content published; early ranking signals
- Content refresh results (before/after traffic for refreshed pages)

**Section 6: Authority and links**
- New referring domains acquired (count, avg DR)
- DR/DA trend
- Notable links earned

**Section 7: Next 30 days**
- Top 3 priority actions and expected impact

## Executive report (monthly, 1 page)

For C-suite, VP marketing, or board-level stakeholders. One page maximum.

| Metric | Value | vs. last month | vs. last year |
|---|---|---|---|
| Organic revenue / leads attributed | | | |
| Organic session volume | | | |
| SEO ROI (if calculable) | | | |
| Organic share of total digital traffic | | | |
| Top keyword position movements | | | |

**Written summary (3–5 bullets maximum):**
- "[Specific result]: We ranked #1 for '[keyword]' in June, driving an estimated
  [N] leads at a [value] per lead."
- "We resolved the [technical issue] identified in April; 4,200 pages are now
  properly indexed vs. 1,800 in April."
- "SEO is our lowest-cost acquisition channel: $[X] cost per organic lead vs.
  $[Y] for paid search."

**What to never include in an executive report:** Domain authority, raw keyword count,
backlink count, impression counts without click rates. These are tactical metrics.

## SEO ROI calculation

The SEO ROI formula from [../../references/seo-kpi-reference.md](../../references/seo-kpi-reference.md):

```
SEO ROI = (Organic Revenue - SEO Investment) / SEO Investment × 100
```

**Building the numerator (organic revenue / lead value):**

For ecommerce:
```
Organic revenue = GA4 organic channel revenue (direct attribution)
+ Multi-touch attribution credit (organic's role in assisted conversions)
```

For lead generation / B2B:
```
Organic lead value = Organic leads × Average lead value
Average lead value = Average deal size × Lead-to-close rate
```

For publisher / content business:
```
Organic revenue = Ad revenue from organic sessions + Organic subscription attribution
```

**Building the denominator (SEO investment):**
```
SEO investment = In-house team cost (prorated time) + Agency/contractor fees
+ Tool subscriptions + Content creation cost for SEO
```

**Example:**
- Monthly organic-attributed revenue: $180,000
- Monthly SEO investment: $20,000 (staff + tools + content)
- Monthly SEO ROI: (180,000 - 20,000) / 20,000 × 100 = 800%

Well-executed SEO is typically among the lowest-cost acquisition channels — its
compounding nature drives cost-per-acquisition down over time. Frame ROI against the
business's own paid-channel cost-per-lead, not an external benchmark.

**Conservative attribution note:** GA4 direct attribution often undercounts SEO impact
because many users search organically, close the browser, and return directly later.
Multi-touch attribution models (linear, position-based, data-driven) give a more
accurate picture of SEO's full funnel contribution.

## Organic attribution models

**Last-click attribution (GA4 default):** Credits the last touchpoint before conversion.
Undercounts SEO for brand queries where organic search is a mid-funnel touchpoint.

**First-click attribution:** Credits the first touchpoint. Good for understanding which
SEO pages introduce users to the brand.

**Linear attribution:** Distributes credit equally across all touchpoints. Better for
understanding SEO's role across the funnel.

**Data-driven attribution (recommended):** GA4's machine learning model. Most accurate
for multi-channel businesses. Requires sufficient conversion data to activate.

**For SEO reporting:** Report both last-click and multi-touch attribution. The difference
reveals how much SEO impacts the early funnel stages that other attribution models miss.

## Building the SEO business case

When justifying new SEO investment, build the ROI forward model:

**Step 1: Estimate traffic opportunity**
- Identify target keywords with search volume
- Estimate achievable ranking positions (based on current DR vs. competitor DR)
- Apply a position-based CTR estimate — clicks fall steeply from position 1, the top
  results taking the large majority. Use this site's own Search Console CTR-by-position
  data where available; it beats any generic curve.
- Calculate estimated monthly organic sessions if rankings are achieved

**Step 2: Estimate conversion value**
- Apply site's organic conversion rate to estimated sessions
- Multiply by average lead or order value
- Gross organic revenue opportunity

**Step 3: Calculate the required investment**
- Cost of content creation, link building, technical work needed
- Time to ranking (typically 6–12 months for new content)
- Ongoing maintenance cost

**Step 4: Project 12-month and 24-month ROI**
- Year 1: typically negative or break-even (investment phase)
- Year 2: strongly positive (rankings compound; content accumulates authority)
- 3-year model: most useful for enterprise budget approvals

## Dashboard setup

**Recommended tool:** Looker Studio (Google Data Studio) — free, connects to GA4 and
GSC natively, shareable with stakeholders.

**Dashboard pages:**
1. **Executive overview** — organic sessions (trend), organic revenue, ROI, top keywords
2. **Traffic and rankings** — weekly traffic trend, position tracker, CTR by page
3. **Technical health** — coverage status, CWV scores, crawl stats
4. **Content performance** — top landing pages, new content rankings, refresh impact
5. **Authority** — DR trend, new referring domains, digital PR coverage

**Reporting cadence:**
- Weekly: internal team dashboard review (5 minutes)
- Monthly: full stakeholder report with executive summary
- Quarterly: strategic review — goals vs. actuals, roadmap adjustment
- Annual: budget review with 12-month performance and forward model

## Output format

1. **Monthly performance report** — completed report with all sections above.
2. **Executive one-pager** — simplified view for executive stakeholders.
3. **ROI calculation** — current month and trailing 12-month ROI with methodology.
4. **Looker Studio dashboard template** — configured with GA4 and GSC data sources.
5. **Business case model** (if needed) — forward projection for investment decision.

## Template

Use [templates/monthly-report-template.md](templates/monthly-report-template.md) — a ready-to-fill monthly report with the metric tables and ROI formula.

## Common pitfalls

- **Reporting rankings and DR to executives** instead of revenue, leads, and ROI.
- **Claiming ROI from last-click attribution alone,** which undercounts organic's early-funnel role.
- **Presenting modeled estimates** (traffic, ROI projections) as precise facts instead of ranges.
- **Vanity metrics** — impressions and "keywords ranking" with no tie to conversions.
- **No baseline or goal,** so the report shows numbers but not whether you're winning.

> Never overstate attribution or invent figures to flatter SEO — model conservatively and label estimates; a credible report beats an impressive one.

## Related Skills

- **seo-tracking-setup** — the measurement stack that powers this reporting.
- **search-console-mastery** — GSC data extraction for reporting.
- [seo-kpi-reference](../../references/seo-kpi-reference.md) — the KPI framework and benchmarks.
- **algorithm-update-response** — explaining traffic fluctuations in reports.
- **enterprise-seo** — executive dashboard for large organizations.
