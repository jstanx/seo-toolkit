---
name: content-strategy
description: >-
  Build a comprehensive SEO content strategy — topic cluster architecture, pillar page
  identification, content calendar planning, content type selection, keyword-to-content
  mapping, and editorial workflow. Works for any business type and any content program
  size. Use when the request is to build a content plan, create a content strategy,
  design topic clusters, plan a content calendar, map keywords to content, identify what
  content to create, structure a blog or resource center, or build topical authority
  through content. Trigger on: "content strategy", "content plan", "topic clusters",
  "pillar pages", "content calendar", "what content should we create",
  "content architecture", "build topical authority", or "content roadmap".
  Pairs with `keyword-research`, `topical-authority`, and `content-briefs`.
metadata:
  version: 0.1.0
---

# Content Strategy

This skill builds an **SEO-driven content strategy** — the architecture, prioritization,
and publishing plan that turns keyword research into organic traffic. Content is the
primary vehicle for SEO: without a systematic strategy, content programs fragment,
cannibalize each other's rankings, and fail to build the topical authority that earns
sustained rankings.

## When to use this skill

- Starting a new blog or content program from scratch.
- Existing content is producing little organic traffic (no strategy underlying it).
- Keyword research has been completed and needs to be translated into a content plan.
- Scaling content output and needing a systematic framework.
- Building topical authority in a new subject area.
- Redesigning a content section or resource hub.
- Preparing a content roadmap for the next quarter or year.

## Before you start

Read `seo-foundation.md` for business goals, audience personas, and priority keywords.
Pull the keyword clusters and gap analysis from the **keyword-research** and
**seo-competitive-analysis** skills if available.

## The topic cluster model

The topic cluster model is the most effective content architecture for organic SEO.
It builds topical authority by demonstrating comprehensive coverage of a subject area,
with clear internal linking connecting all pieces.

**Structure:**
```
Pillar Page (Hub)
├── Cluster Article 1 (subtopic)
├── Cluster Article 2 (subtopic)
├── Cluster Article 3 (subtopic)
├── Cluster Article 4 (subtopic)
└── Cluster Article 5 (subtopic)
```

**Pillar page:**
- Covers the broad parent topic comprehensively at a high level (3,000–5,000 words).
- Targets a head term with high search volume and moderate-to-high difficulty.
- Links to every cluster article in the cluster.
- Is the "canonical" answer to "what is [topic]" or "guide to [topic]."
- Often the most-linked internal page in its cluster.

**Cluster articles:**
- Each covers one specific subtopic of the pillar in depth (1,000–3,000 words).
- Targets a long-tail keyword with lower difficulty.
- Must link back to the pillar page.
- Should link to 2–3 other relevant cluster articles.
- Collectively, cluster articles cover the full question space around the pillar topic.

**Number of clusters:** For most businesses, 3–7 active clusters is more effective than
20 thin clusters. Depth within a cluster beats breadth across clusters.

## Content type selection

Match content type to search intent and business goal:

| Content type | Best for | Search intent | Conversion potential |
|---|---|---|---|
| **How-to guide** | Skill education, product usage | Informational | Low-medium |
| **Comparison page** | "Best X vs. Y", "Top 10 X" | Commercial investigation | High |
| **Case study** | Social proof, authority | Commercial investigation | High |
| **Definition/glossary** | Awareness, topical authority | Informational | Low |
| **Tool/calculator** | Utility, link acquisition | Informational/Transactional | Medium |
| **Original research/data** | Authority, link acquisition, coverage | Informational | Low-medium |
| **Product/service page** | Direct conversion | Transactional | Very high |
| **Landing page** | Campaign-specific conversion | Transactional | Very high |
| **FAQ hub** | Featured snippets, long-tail coverage | Informational | Low |
| **Pillar page** | Topical authority, head term ranking | Informational | Medium |
| **Template/checklist** | Utility, link acquisition | Informational | Medium |

## Content calendar structure

A content calendar maps:
- **Cluster** — which cluster does this piece belong to?
- **Content type** — article, guide, comparison, etc.
- **Primary keyword** — the target keyword with volume and difficulty.
- **Target persona** — which audience segment does this serve?
- **Intent** — informational, commercial, transactional.
- **Publication date** — when it will be published.
- **Status** — planned / in briefing / in writing / in review / published.
- **Owner** — who is responsible.

**Publishing cadence guidance:**
- Quality > quantity. One 2,000-word, well-researched article per week outperforms
  five thin 500-word pieces per week.
- Consistency matters more than volume. A reliable weekly cadence beats sporadic bursts.
- For new sites: focus 80% of content on bottom-of-funnel and commercial topics in
  the first 6 months; organic informational traffic takes longer to convert.
- For established sites: mix of pillar pages, cluster articles, and content refreshes.

## Content prioritization matrix

Not all content is equally worth creating. Score each planned piece:

| Factor | Scoring |
|---|---|
| **Business value** | Will this content drive leads, sales, or qualified traffic? (1–5) |
| **Search volume** | Monthly searches for primary keyword (1=under 100, 5=over 10,000) |
| **Keyword difficulty** | How competitive is the keyword vs. site authority? (5=easy, 1=very hard) |
| **Strategic fit** | Does this build topical authority in a priority cluster? (1–5) |
| **Link acquisition potential** | Will this attract backlinks? (1–5) |

Sum the scores. Highest scores = build first.

**Override rule:** Quick wins (content with an existing page already ranking 4–20) should
always be prioritized over creating new content — they have existing authority and only
need optimization.

## Content differentiation ("information gain")

Google increasingly rewards content that provides **information gain** over
existing search results — something not available by reading the pages that already rank.

Before creating any content piece, ask:
- What does this say that the top 3 results do not?
- Does this include original data, research, or firsthand experience?
- Is there a unique angle, framework, or perspective?
- Does this go deeper on a subtopic the competition treats superficially?

Content that is a summary of what already exists provides no information gain and will
struggle to rank above well-established competitors.

**Sources of information gain:**
- Original research and surveys
- Proprietary data and benchmarks
- Firsthand experience and case studies
- Expert interviews with unique insights
- Novel frameworks or methodologies
- Counter-intuitive conclusions with evidence

## Content formats to maximize SERP features

Include in the content plan for each piece:
- **FAQ section** (People Also Ask coverage; FAQPage schema candidate)
- **Numbered steps** (Featured snippet candidate for "how to" queries)
- **Comparison tables** (Featured snippet candidate for "X vs. Y" and "best X" queries)
- **Definition box** (Featured snippet candidate for "what is X" queries)

## Output format

Deliver a content strategy containing:

1. **Cluster map** — 3–7 priority clusters; pillar page + 5–10 cluster article titles per
   cluster, with keywords.
2. **Content gap summary** — the most important missing content identified through
   keyword and competitive research.
3. **Prioritized content backlog** — all planned pieces scored and sorted; top 20 as
   the immediate action list.
4. **Content calendar template** — first 90 days of planned content, with type, keyword,
   persona, intent, and owner fields.
5. **Content type recommendations** — which types to emphasize based on business goals.
6. **Differentiation strategy** — what unique angles, data, or expertise the content
   program will use to provide information gain.

See [references/cluster-example.md](references/cluster-example.md) for a complete worked topic-cluster example (pillar + clusters + internal links).

## Template

Plan the backlog and 90-day cadence in [templates/content-calendar.md](templates/content-calendar.md) — scored backlog plus a weekly calendar.

## Common pitfalls

- **Publishing volume for its own sake** instead of comprehensive topic coverage — thin breadth doesn't build authority.
- **Starting clusters before the pillar exists,** so cluster articles have nothing authoritative to link up to.
- **Chasing trends with no business connection;** traffic that never converts is a vanity metric.
- **No differentiation plan** — re-publishing the article that already ranks adds no information gain and won't displace it.
- **Ignoring the existing library;** new content often cannibalizes or duplicates pages a refresh would have fixed faster.

## Related Skills

- **keyword-research** — keyword clusters that feed into the content architecture.
- **topical-authority** — assessing and improving coverage depth per cluster.
- **content-briefs** — turning each content plan item into a detailed brief.
- **content-audit-refresh** — integrating content refresh into the overall content plan.
- **seo-competitive-analysis** — content gap analysis driving new content priorities.
- **internal-linking** — linking structure to implement alongside content publication.
