---
name: seo-competitive-analysis
description: >-
  Analyze the organic search competitive landscape — identify who the real SEO
  competitors are, map their keyword and content strengths, find keyword and content
  gaps to exploit, assess their backlink profiles, and build a prioritized opportunity
  roadmap. Works for any business type. Use when the request is to research competitors,
  find what competitors rank for, identify content gaps vs. competitors, understand
  competitor backlink profiles, benchmark organic performance against the market, or
  build a competitive SEO strategy. Trigger on: "competitor keyword analysis",
  "what are competitors ranking for", "content gap analysis", "competitive SEO audit",
  "who are our SEO competitors", "competitor backlink research", or "benchmark our SEO
  against competitors".
  Pairs with `keyword-research`, `backlink-profile-analysis`, and `content-strategy`.
metadata:
  version: 0.1.0
---

# SEO Competitive Analysis

This skill maps the **organic search competitive landscape** and converts it into an
actionable gap-and-opportunity roadmap. Understanding who you are actually competing
against in Google (not just in the market) is the fastest route to identifying where
to invest content and authority effort.

The key insight: your SEO competitors and your business competitors are often different.
A blog, an affiliate site, or a directory may outrank you for your core terms even
though you would never call them a business competitor.

## When to use this skill

- Entering a new keyword space and needing to understand the competitive landscape.
- Building or updating a content strategy and needing to know what competitors cover.
- Link building research: who links to competitors but not to you.
- Diagnosing why the site isn't ranking despite good on-page optimization.
- Quarterly competitive intelligence updates.
- Identifying the fastest traffic opportunities (gaps in competitor coverage).

## Before you start

Read `seo-foundation.md` for the initial competitor list and priority keyword set. If
it is missing, start there. The foundation's competitor list is a starting point —
this skill often reveals additional competitors not initially identified.

## Step 1: Identify your real SEO competitors

Pull the top 5–10 ranking domains for your 3–5 highest-priority keywords. List every
domain that appears. These are your actual SEO competitors, whatever the business
relationship.

Categories to watch for:
- **Direct competitors** — same product/service category
- **Publishers/media sites** — blogs, industry news sites ranking for informational terms
- **Aggregators/directories** — G2, Capterra, Trustpilot, Yelp, TripAdvisor
- **Affiliate sites** — review and comparison sites monetizing your keywords
- **Tools and calculators** — free tools that rank for your commercial keywords

Note which competitor types dominate each intent category. Publishers tend to own
informational queries; aggregators own "best X" commercial queries; direct competitors
own transactional queries.

## Step 2: Keyword gap analysis

In a keyword-gap tool, enter the target domain and 3–5 competitors.
Filter for:

- **Missing keywords** — competitors rank in top 10; you rank outside top 100 or don't
  rank at all. These represent content opportunities.
- **Weak keywords** — competitors rank in top 10; you rank 11–30. These represent
  optimization opportunities.
- **Strong keywords** — you rank in top 10; competitors don't. Defend these with
  content freshness and internal linking.

Filter the gap list for:
- Volume ≥ 100/mo (unless high business value at lower volume)
- Keyword difficulty ≤ site's realistic competitive threshold (based on DR/DA)
- Commercial or informational intent (skip navigational)

Cluster gap keywords by topic. A cluster of 5 related gap keywords = strong signal to
build a new content piece or cluster.

## Step 3: Content gap analysis

Beyond keyword gaps, identify **topic gaps** — subjects the competitor covers
comprehensively that you do not address at all.

For the top 3 competitors, review:
- Their blog category structure and most-trafficked content (a traffic-analytics tool)
- Their top pages by organic traffic (a backlink tool's top-pages report)
- Their topic cluster architecture (look for pillar pages with many linking cluster pages)
- Any content format they use that you don't (tools, templates, calculators, glossaries,
  comparison hubs)

Map gaps to your keyword clusters. A content gap with corresponding keyword demand is
the highest-priority content investment.

## Step 4: SERP feature share analysis

For your priority keyword set, identify:
- Which competitors consistently win featured snippets
- Which appear in AI Overviews
- Which win People Also Ask boxes
- Which have Knowledge Panels

Note the pattern: competitors with dense FAQ sections, structured step-by-step content,
and clear entity markup tend to dominate SERP features. This informs content structure.

## Step 5: Backlink gap analysis

In a link-intersect tool, identify:
- Domains linking to 2+ of your competitors but not to you (highest-priority outreach targets)
- Types of content that attracted those links (original research, tools, guides, news)
- The anchor text used by those links (reveals keyword associations)

Prioritize link targets by:
1. Topical relevance (linking domain covers your subject area)
2. Authority (DR 30+ for meaningful impact)
3. Reachability (editorial vs. directory vs. paid)
4. Linkable content match (do you have something worth linking to in that context?)

## Step 6: Authority benchmarking

Compare the site's authority metrics against each competitor:

| Metric | Your site | Competitor 1 | Competitor 2 | Competitor 3 |
|---|---|---|---|---|
| Domain Rating (DR) | | | | |
| Referring domains | | | | |
| Organic traffic (est.) | | | | |
| Organic keywords | | | | |
| Top content (traffic) | | | | |

**Interpretation:**
- DR gap > 20 = authority deficit; close with link building before competing on
  difficult keywords.
- DR gap ≤ 10 = authority parity; content depth and on-page quality are the primary
  differentiators.
- Competitors with 10x your referring domains are not short-term targets; identify
  lower-authority competitors with overlapping audiences instead.

## Step 7: Build the opportunity roadmap

Prioritize opportunities by the matrix:

| Opportunity type | Impact | Effort | Priority |
|---|---|---|---|
| GSC quick wins (position 4–20) | High | Low | P1 — act now |
| Keyword gaps with KD ≤ site DR | High | Medium | P1 — schedule soon |
| Content gaps in core topic clusters | High | Medium | P2 — plan |
| High-authority link targets identified | High | High | P2 — start outreach |
| Keyword gaps with KD > site DR + 10 | Medium | High | P3 — build authority first |

## Output format

Deliver a competitive analysis report containing:

1. **SEO competitor map** — who the real SEO competitors are by keyword category.
2. **Keyword gap table** — top 20–50 gap keywords clustered by topic.
3. **Content gap summary** — topics competitors cover that you don't; format gaps.
4. **SERP feature share** — who wins what features for core queries.
5. **Backlink gap list** — top 15–25 link targets linking to competitors but not you.
6. **Authority benchmark** — side-by-side metrics comparison.
7. **Opportunity roadmap** — prioritized list of actions with impact/effort ratings.

## Template

Work through [templates/competitive-analysis-worksheet.md](templates/competitive-analysis-worksheet.md) — competitors, gaps, and a prioritized opportunity roadmap.

## Common pitfalls

- **Benchmarking against brand competitors instead of search competitors** — the sites outranking you are often not the ones sales worries about.
- **Comparing raw DR/DA without topical context.** A smaller, tightly-focused competitor routinely outranks a bigger generalist on-topic.
- **Mistaking correlation for cause** — a rival ranking with many backlinks doesn't prove links are *why*; verify against content depth and intent fit.
- **Producing a gap list with no prioritization,** so the team copies competitors indiscriminately instead of attacking winnable gaps first.
- **Running it once.** Competitive position shifts continuously; re-run quarterly or after major ranking changes.

> Third-party competitor metrics (traffic, keywords, links) are modeled estimates, not measured truth — treat them as directional and flag inferences as `(assumption)`.

## Related Skills

- **seo-foundation** — competitor list and baseline context.
- **keyword-research** — seed keywords for gap analysis.
- **content-strategy** — converts content gaps into a content plan.
- **link-building-strategy** — uses backlink gap to set outreach priorities.
- **topical-authority** — maps content gaps to topical coverage requirements.
- **serp-analysis** — per-keyword competitive SERP breakdown.
