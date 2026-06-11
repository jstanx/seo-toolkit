# SEO Audit Rubric

A scored framework for evaluating the organic search health of any website. Six dimensions, each 0–3. Use with the **seo-auditor** agent or any skill that needs a structured baseline.

**Total score: /18.** Scores map to a maturity stage; each dimension flags specific remediation actions.

---

## Dimension 1: Technical Health (0–3)

Can search engines efficiently crawl, render, and index the site?

| Score | Criteria |
|---|---|
| 0 | Major crawl blockers (robots.txt, noindex on key pages, no HTTPS, 4xx/5xx on core pages); Core Web Vitals all "Poor" |
| 1 | Some crawl/index issues on non-trivial pages; 1–2 CWV metrics "Needs Improvement"; mobile usability errors present |
| 2 | Core pages crawlable and indexed; most CWV metrics "Good"; minor technical issues (orphan pages, redirect chains, missing sitemaps on large site) |
| 3 | All critical pages indexed; all three CWV "Good"; clean robots.txt; accurate XML sitemap; no redirect chains; structured data valid; no crawl budget waste |

**Key checks:** GSC Coverage report (indexed vs. excluded), Core Web Vitals report (CrUX data), mobile usability report, robots.txt file, sitemap submission and freshness, server response codes on critical URLs.

---

## Dimension 2: On-Page Optimization (0–3)

Are individual pages optimized for their target queries and search intent?

| Score | Criteria |
|---|---|
| 0 | Missing or duplicate title tags; no meta descriptions; H1 absent or duplicated; content clearly mismatches search intent |
| 1 | Basic on-page elements present but not optimized; generic or truncated titles; no keyword-intent alignment evident |
| 2 | Title tags keyword-focused and within length limits; meta descriptions present and compelling; H1 matches intent; URLs clean and descriptive |
| 3 | Title tags front-load primary keyword, are unique, within 60 chars; meta descriptions 150–160 chars, action-oriented; H1 unique per page; semantic/LSI keywords throughout body; schema markup on key templates; internal links with descriptive anchor text |

**Key checks:** a crawl (for title/meta/H1 issues); intent analysis of top-10 SERP for each target keyword; URL structure review; schema coverage audit.

---

## Dimension 3: Content Quality & Topical Authority (0–3)

Does the site's content match user needs, demonstrate expertise, and build topical coverage?

| Score | Criteria |
|---|---|
| 0 | Thin, generic, or duplicate content; no topical focus; no author information; appears AI-generated without editorial review |
| 1 | Some quality content but inconsistent; topic coverage fragmented; no content strategy evident; partial keyword cannibalization |
| 2 | Core pages cover topics adequately; some cluster structure; author bios present; content updated periodically; primary intents served |
| 3 | Deep, original content on priority topics; comprehensive topic cluster architecture; consistent E-E-A-T signals; content updated systematically; featured snippet presence; no significant cannibalization; content decay addressed |

**Key checks:** Content audit (traffic decay, thin pages, cannibalization); topical coverage vs. competitors; featured snippet share; author schema coverage; duplicate/near-duplicate content analysis.

---

## Dimension 4: Authority & Off-Page Signals (0–3)

Does the site have the external authority to compete for its target keywords?

| Score | Criteria |
|---|---|
| 0 | No meaningful backlink profile; Domain Rating under 10; no brand mentions; no press coverage |
| 1 | Small number of relevant backlinks; DR 10–29; limited brand mentions; no active link acquisition |
| 2 | Moderate backlink profile with topically relevant referring domains; DR 30–49; some press coverage; brand mentioned in industry context |
| 3 | Strong backlink profile from authoritative, topically relevant domains; DR 50+; consistent digital PR coverage; brand cited as reference; clean anchor text distribution; no toxic links requiring disavow |

**Key checks:** referring domains and DR (from a backlink tool); anchor text distribution; toxic/spammy link audit; brand mention monitoring; competitor backlink gap analysis.

---

## Dimension 5: Local & Entity Signals (0–3)

For local businesses: are local signals optimized? For all sites: is the brand entity established?

| Score | Criteria |
|---|---|
| 0 | No GBP (for local businesses); no schema entity markup; brand not recognizable in Knowledge Graph; NAP inconsistencies across web |
| 1 | GBP present but incomplete; basic Organization schema; limited entity corroboration; inconsistent citations |
| 2 | GBP optimized with complete profile, regular posts, and review responses; Organization schema with sameAs links; consistent NAP; listed in primary directories |
| 3 | Local: GBP fully optimized, active, with strong review velocity; top-3 local pack position for key terms; broad citation profile; local schema. Entity: Knowledge Panel present or targeted; comprehensive sameAs network; Wikidata entry; entity recognized in AI answers |

**Key checks:** GBP completeness and activity score; local pack rankings; citation audit (a citation tool); Organization/LocalBusiness schema; Knowledge Panel check; entity recognition checks.

---

## Dimension 6: Measurement & Reporting (0–3)

Is organic search performance being tracked, analyzed, and acted upon?

| Score | Criteria |
|---|---|
| 0 | No Google Search Console; no analytics; no rank tracking; SEO decisions made without data |
| 1 | GSC connected but not actively monitored; basic analytics; no rank tracking; no regular reporting cadence |
| 2 | GSC actively monitored; GA4 with organic segment; rank tracking for primary keywords; monthly reporting; core KPIs identified |
| 3 | GSC deeply integrated (coverage alerts, performance filters, API); GA4 with SEO conversion events; rank tracking for full keyword set with SERP feature tracking; regular reporting tied to business KPIs; ROI calculated; algorithm update monitoring in place |

**Key checks:** GSC connection and data health; GA4 organic segments and conversion tracking; rank tracking tool and keyword coverage; reporting cadence and KPI alignment.

---

## Scoring Summary

| Total Score | Maturity Stage | What it means |
|---|---|---|
| 0–5 | Critical | Fundamental problems blocking growth; fix technical and on-page first |
| 6–9 | Developing | Basic presence; quick wins available; structured improvement plan needed |
| 10–13 | Established | Solid foundation; competitive in medium-difficulty keywords; focus on authority and content depth |
| 14–16 | Advanced | Strong across most dimensions; marginal gains available through optimization and content scaling |
| 17–18 | Elite | Top-tier performance; maintain and extend; monitor algorithm changes closely |

---

## Audit Output Template

For each dimension: score + the top 1–2 specific issues found + the recommended fix + owning skill.

Example:

| Dimension | Score | Top Issues | Fix | Owning Skill |
|---|---|---|---|---|
| Technical Health | 1/3 | 38 pages blocked by robots.txt (including /blog); 2 core pages returning 404 | Fix robots.txt; set up 301 redirects | technical-seo-audit |
| On-Page | 2/3 | 14 duplicate title tags; meta descriptions missing on 22% of pages | Rewrite titles; add metas via template | on-page-optimization |
| Content | 1/3 | No topic cluster structure; 6 pages targeting same keyword | Build content plan; consolidate cannibalizing pages | content-strategy |
| Authority | 1/3 | DR 18; no active link building; 3 toxic referring domains | Start link outreach; disavow identified links | link-building-strategy |
| Local/Entity | 2/3 | GBP incomplete (no hours, no photos); Organization schema missing sameAs | Complete GBP; add sameAs to schema | google-business-profile |
| Measurement | 1/3 | GSC connected but no conversion tracking in GA4; no rank tracking | Set up GA4 organic goals; add rank tracker | seo-tracking-setup |
