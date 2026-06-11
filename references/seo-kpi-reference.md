# SEO KPI Reference

A reference for the metrics, KPIs, and reporting structures used across the SEO Toolkit. Used by **seo-tracking-setup**, **seo-reporting-roi**, **search-console-mastery**, and **performance-analyst** agent.

---

## Tier 1 — Business KPIs (connect SEO to revenue)

These are the metrics that justify SEO investment to stakeholders.

| KPI | Definition | How to measure |
|---|---|---|
| **Organic revenue** | Revenue directly attributed to organic search sessions | GA4: Sessions source/medium = organic / (none); connected to purchase events or CRM |
| **Organic leads / conversions** | Form fills, sign-ups, trials, calls attributed to organic | GA4 conversion events filtered to organic source |
| **Organic pipeline (B2B)** | Deals influenced by organic search in CRM | UTM tracking + CRM attribution; requires Sales alignment |
| **SEO ROI** | (Revenue from organic − SEO investment) ÷ SEO investment × 100 | Requires clean revenue attribution; benchmark against the business's own paid-channel cost-per-lead |
| **Cost per organic acquisition** | Total SEO spend ÷ organic conversions | Monthly SEO spend / GA4 organic conversions |

---

## Tier 2 — Performance KPIs (measure organic health)

Track these monthly. Trend direction matters more than absolute values.

| KPI | Definition | Benchmark / Target |
|---|---|---|
| **Organic sessions** | Visits from organic search | Track MoM and YoY; segment by device |
| **Organic clicks (GSC)** | Clicks to the site from Google Search | Trend up; compare to impressions growth |
| **Total impressions (GSC)** | Times site appeared in search results | Leading indicator; often rises before clicks |
| **Average position (GSC)** | Mean ranking across all tracked queries | Directional; position 1–3 = ~60% of clicks; position 4–10 = ~20% |
| **Organic CTR (GSC)** | Clicks ÷ impressions | Industry avg ~2–3%; optimize title/meta for low-CTR/high-impression pages |
| **Branded vs. non-branded split** | % of organic clicks from branded queries | Non-branded share = measure of SEO reach beyond existing audience |
| **Keyword visibility** | % of tracked keywords ranking in top 10 | Track in a rank tracker |
| **Pages with organic traffic** | Count of URLs receiving at least 1 organic session | Growth = content program health |

---

## Tier 3 — Diagnostic KPIs (identify specific issues)

Use these for investigation, not executive reporting.

| KPI | Source | What it diagnoses |
|---|---|---|
| **Indexed pages vs. submitted** | GSC Coverage | Crawl/indexation health; large gap = technical issue |
| **Core Web Vitals pass rate** | GSC CWV report | % of URLs in "Good" threshold; track over time |
| **Crawl errors (4xx, 5xx)** | GSC + crawl tool | Broken pages; server issues |
| **Referring domains growth** | a backlink tool / a backlink/keyword tool | Link acquisition velocity |
| **New referring domains / month** | a backlink tool / a backlink/keyword tool | Link building output |
| **Organic bounce rate / engagement** | GA4 | Content quality signal; compare by landing page |
| **Organic page/session depth** | GA4 | Internal linking effectiveness |
| **Featured snippets owned** | a rank tracker | SERP feature capture |
| **Average DR/DA of new links** | Link tool | Link quality trend |

---

## Reporting Cadences

### Weekly (internal team)
- Organic clicks and impressions vs. prior week (GSC)
- Ranking movements on priority keywords (rank tracker)
- New indexation issues (GSC Coverage)
- Any major algorithm update activity (a SERP-volatility tracker)

### Monthly (stakeholder report)
- Organic sessions, conversions, and revenue (GA4)
- Organic clicks, impressions, CTR (GSC)
- Keyword visibility (rank tracker)
- Backlinks gained/lost (link tool)
- Top organic landing pages (GA4)
- Technical health summary (crawl tool)
- Content published and updated count

### Quarterly (strategy review)
- YoY organic traffic and conversion growth
- Content coverage vs. competitors (gap analysis)
- Backlink profile health and authority growth
- E-E-A-T and topical authority assessment
- SEO ROI calculation
- Roadmap update and priority revision

---

## SEO ROI Calculation

```
SEO ROI = ((Organic Revenue - SEO Investment) / SEO Investment) × 100

Example:
  Monthly organic revenue attributed:  $45,000
  Monthly SEO investment (agency/tools): $5,000
  ROI = ((45,000 - 5,000) / 5,000) × 100 = 800%
```

**Caveats:**
- Attribution model matters: last-click undervalues SEO; data-driven or linear attribution is more accurate.
- Include assisted conversions (organic touch in a multi-channel path).
- For B2B with long sales cycles, use pipeline influenced rather than closed revenue.
- SEO is typically one of the lowest cost-per-acquisition channels because results compound over time. Local SEO ROI often materializes faster; enterprise SEO takes longer to pay back.

---

## Tool-to-Metric Mapping

| Metric | Primary Tool | Secondary |
|---|---|---|
| Organic traffic | GA4 | another analytics platform |
| Organic conversions | GA4 | CRM |
| Rankings | a rank tracker | GSC (limited) |
| Impressions / CTR | Google Search Console | — |
| Backlinks | a backlink tool | GSC (Links report) |
| Technical health | a site crawler / a site-audit tool | GSC |
| Core Web Vitals | GSC + PageSpeed Insights | a performance-testing tool |
| Local rankings | a local rank tracker | — |
| Featured snippets | a rank tracker | — |
| Brand mentions | Google Alerts / a brand-monitoring tool | backlink-tool alerts |

---

## Reporting Format Guidance

- Lead with business KPIs (revenue, conversions, ROI) — these are what stakeholders care about.
- Use trend charts (MoM or YoY), not standalone numbers.
- Always include a "What drove this" narrative — numbers alone don't tell the story.
- Separate wins from issues; include one "what's next" action per section.
- Avoid vanity metrics (raw ranking for a keyword no one searches) in executive reports.
