---
name: enterprise-seo
description: >-
  Manage SEO at enterprise scale — governance frameworks, SEO template systems,
  cross-functional collaboration (engineering, content, product, legal), crawl
  management for large sites, log file analysis, SEO for CMS and platform governance,
  site-wide technical standards, SEO KPI reporting to executive stakeholders, and
  organizational SEO maturity. Use when the request is to manage enterprise SEO,
  build SEO governance, establish SEO standards at a large organization, create SEO
  templates for a large site, manage SEO across multiple teams or stakeholders, build
  an SEO center of excellence, or scale SEO processes across a large content operation.
  Trigger on: "enterprise SEO", "SEO governance", "large site SEO", "SEO at scale",
  "SEO center of excellence", "SEO templates for large sites", "cross-team SEO",
  "SEO for enterprise CMS", "SEO standards documentation", or "multi-team SEO".
  Pairs with `technical-seo-audit`, `crawl-budget-management`, and `seo-reporting-roi`.
metadata:
  version: 0.1.0
---

# Enterprise SEO

This skill manages **SEO at enterprise scale** — sites with 50,000+ pages, multiple
content teams, complex technology stacks, and organizational structures where SEO must
be embedded across engineering, content, product, marketing, and legal functions. At
enterprise scale, individual optimization is less important than systems, standards,
and governance that prevent SEO regressions from happening at scale.

## When to use this skill

- Managing SEO on a large site (50,000+ URLs) or across multiple teams and stakeholders.
- Establishing SEO governance, template standards, and review gates.
- Preventing SEO regressions from shipping at scale.
- Building executive reporting and an SEO operating model for an organization.

## Before you start

Map the landscape first: the CMS and templates in play, who owns what (engineering,
content, product, legal), the deploy process, and where SEO can insert review gates. At
enterprise scale the work is governance and prevention, not page-by-page fixes.

## What changes at enterprise scale

| Factor | Small site | Enterprise site |
|---|---|---|
| Primary SEO risk | Under-optimization | Regression and governance failures |
| Core SEO activity | Building what's missing | Preventing what exists from breaking |
| Team structure | 1 SEO owns everything | SEO team + embedded SEOs + stakeholder alignment |
| Technical complexity | One CMS, one team | Multiple CMSs, multiple engineering teams |
| Content velocity | Dozens of articles/year | Hundreds or thousands/month |
| Crawl management | Not a concern | Critical — crawl budget allocation |
| Template changes | Simple edits | Engineering sprints, QA, rollback plans |
| Reporting | Individual keyword tracking | Aggregate KPI dashboards for executives |

## The enterprise SEO governance model

Enterprise SEO is fundamentally about **preventing problems** before they ship to
millions of pages. The governance model:

### 1. SEO standards documentation

Create and maintain a living SEO standards document that defines requirements for every
page template and content type:

- **Title tag format** per page type (product pages, category pages, blog posts,
  landing pages, location pages)
- **Meta description length and format** per page type
- **Heading hierarchy requirements** (only one H1, logical H2/H3 structure)
- **Canonical tag requirements** (when to self-canonical, when to canonical elsewhere)
- **Image requirements** (alt text format, max file size, format standards)
- **Internal linking requirements** (minimum links per template type)
- **Schema markup per page type** (what schema is required on what templates)
- **noindex/nofollow policy** (which URL patterns are excluded from indexation)
- **Core Web Vitals performance budgets** per page type

This document is the reference that engineering teams, content teams, and product
managers use to make SEO-compliant decisions without needing to ask the SEO team for
every judgment call.

### 2. SEO review gates in the development process

Establish mandatory SEO review checkpoints in the engineering development cycle:

**Pre-development:** SEO requirements written into every ticket that affects URLs,
templates, content rendering, robots.txt, or navigation. SEO team reviews the ticket
scope before development begins.

**Pre-launch:** SEO checklist required for all site launches, template launches,
CMS changes, and migration events. Common items:
- Canonical tags verified on staging
- robots.txt verified (no accidental disallow changes)
- XML sitemap verified (includes new URLs, excludes noindex pages)
- Redirects verified for any moved or removed pages
- Schema markup present on new templates
- CWV on staging environment

**Post-launch:** Monitor GSC Coverage and traffic for 2 weeks after any significant
site change. Establish a rollback threshold: if organic traffic drops >15% in 7 days,
trigger investigation.

### 3. Template-level SEO

Enterprise SEO is template-level optimization — not page-by-page. When a template
serves 100,000 pages, a single improvement or regression affects 100,000 pages
simultaneously.

**Template SEO audit process:**
1. Identify all page templates in the CMS.
2. For each template: sample 10–20 rendered pages; assess against the SEO standards
   document.
3. Prioritize templates by page count × traffic potential.
4. Improvements are engineering tickets, not content edits.

**Template monitoring:**
- Set up GSC custom filters per URL pattern (to monitor performance by template).
- Track ranking and traffic per template section monthly.
- Set up scheduled crawl audits to detect template regressions automatically.

### 4. Cross-functional SEO integration

**Engineering:** SEO requirements in every sprint planning process for any work touching
URLs, rendering, metadata, or navigation. An SEO engineer or technically proficient SEO
embeds in the engineering team or reviews every ticket.

**Content:** Content team follows the SEO standards document and uses content brief
templates (see **content-briefs**) for new content. An editorial workflow includes
an SEO review step before publishing.

**Product:** Product roadmap includes SEO impact assessment for features that affect
URL structure, navigation, filtering, or content architecture.

**Legal:** Legal review for any SEO-adjacent decisions: affiliate disclosures, GDPR
consent popups (intrusive interstitials risk), content removal requests (DMCA, right
to erasure — each removal requires a redirect strategy).

**Paid media:** SEO and paid teams should share keyword data, landing page insights,
and audience data. Conflicts between paid and organic (e.g., bidding on brand terms)
should be resolved at the channel level.

## Crawl budget management for enterprise sites

For sites with 100,000+ pages, crawl budget allocation is a primary SEO concern.
Google allocates a crawl budget per site; wasted crawls on low-value pages mean high-value
pages get crawled less frequently.

**Enterprise crawl budget priorities:**
1. **XML sitemap hygiene:** Only indexable, canonical, non-redirecting URLs in sitemaps.
2. **robots.txt precision:** Block specific crawl-wasting URL patterns (facets, parameters,
   session IDs, print pages, duplicate pages).
3. **Redirect chain elimination:** 301 chains (A → B → C → D) waste crawl budget.
   All redirects should be direct (A → D).
4. **Canonical consolidation:** Near-duplicate pages with canonical tags pointing to
   the preferred URL reduce duplicate crawling.
5. **Log file analysis:** The only way to know what Google is actually crawling.
   (See **crawl-budget-management** for full log file analysis workflow.)

## Log file analysis at enterprise scale

Log file analysis is essential at enterprise scale because:
- Crawl simulation tools can't replicate actual Googlebot behavior
- Large sites have crawl patterns that reveal systematic issues not visible in GSC

**Enterprise log file analysis process:**
1. Access server access logs (Apache/nginx) or use a CDN log export (Fastly, Cloudflare).
2. Filter to Googlebot user-agent.
3. Analyze: which pages are crawled most frequently? Which URLs in the crawl have no
   ranking value? What is the crawl-to-index ratio?
4. Tools: a log file analyzer, an enterprise crawler, and a real-time site-change monitor.
5. Output: a monthly crawl budget efficiency report — crawl budget spent on value vs.
   wasted crawl.

## SEO metrics for executive reporting

Executive stakeholders need different metrics than the SEO team's daily tracking.
Focus on business outcomes and aggregate trends:

**Monthly executive dashboard metrics:**
| Metric | Description |
|---|---|
| **Organic sessions** | Total, with YoY trend |
| **Organic-driven revenue / leads** | Business outcome, not SEO metric |
| **Organic market share** | Share of voice in the target keyword set |
| **Indexed page count** | Healthy indexation as a proxy for site health |
| **Core Web Vitals score** | % of pages in "Good" threshold |
| **Organic SEO ROI** | Revenue attributable to organic / estimated SEO cost |
| **Top keyword position movements** | Strategic keyword tracking (highlight wins) |

**What not to report to executives:** Individual keyword rankings, raw backlink counts,
DR/DA, individual page metrics. These are tactical details, not strategic outcomes.

## SEO technology stack for enterprise

| Need | Tool |
|---|---|
| Rank tracking at scale | an enterprise rank tracker |
| Technical audit at scale | an enterprise crawler |
| Log file analysis | a log file analyzer |
| Real-time monitoring | a site-change monitoring tool (alerts on site changes) |
| Link analysis | a backlink tool |
| Reporting and data integration | Looker Studio (Data Studio), Tableau, BigQuery |
| GSC at scale | GSC API (pull data beyond the 1,000-row UI limit) |
| A/B testing | an SEO split-testing platform |

## SEO team structure (center of excellence model)

**Core SEO team:**
- SEO Director / Head of SEO
- Technical SEO specialist(s)
- Content SEO specialist(s)
- Link building / digital PR specialist(s)
- SEO analyst / data specialist

**Embedded model:**
- Technical SEO embedded in or closely aligned with engineering teams
- Content SEO embedded in or closely aligned with editorial teams
- Local/international SEO aligned with regional teams

**Agency vs. in-house:** Large enterprises typically combine an in-house SEO team
(owns strategy, governance, institutional knowledge) with specialist agencies (link
building, digital PR, specific market expertise).

## Output format

1. **SEO standards document** — requirements per template and page type; the reference
   document for all teams.
2. **Development review checklist** — pre-launch SEO checklist for engineering sprints
   and site launches.
3. **Template audit results** — SEO status per template ranked by page count and
   traffic impact.
4. **Crawl budget analysis** — crawl efficiency report from log files or GSC crawl
   stats; wasted crawl identification.
5. **Cross-functional SEO workflow** — the process map for how SEO integrates with
   engineering, content, product, and legal.
6. **Executive dashboard** — monthly KPI report template with business-level metrics.
7. **SEO technology audit** — current tools vs. recommended stack for the site's scale.

## Common pitfalls

- **Optimizing page-by-page** when the leverage is template-level — one template fix (or regression) moves thousands of URLs at once.
- **No SEO review gate in the deploy process,** so regressions ship and surface weeks later in traffic.
- **Reporting tactical metrics** (keyword positions, DR) to executives instead of revenue, leads, and ROI.
- **Reasoning about crawl from tools instead of log files** at a scale where crawl budget genuinely matters.
- **Treating SEO as one team's job** rather than embedding standards across engineering, content, and product.

## Related Skills

- **technical-seo-audit** — template-level technical checks.
- **crawl-budget-management** — detailed crawl budget strategy.
- **site-architecture** — architectural governance for large sites.
- **seo-reporting-roi** — executive reporting and business case.
- **seo-experimentation** — A/B testing methodology for enterprise SEO changes.
- **algorithm-update-response** — how enterprise sites respond to core updates.
