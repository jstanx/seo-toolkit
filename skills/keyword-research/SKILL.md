---
name: keyword-research
description: >-
  Discover, expand, cluster, and prioritize the keyword set for any business or
  content topic — from seed keyword to a full, intent-mapped, difficulty-scored
  keyword plan. Covers head terms, long-tail, question keywords, competitor gap
  keywords, and negative keyword identification. Works for any business type. Use when
  the request is to find keywords, build a keyword list, understand what to target, find
  keyword gaps vs. competitors, cluster keywords by intent, or prioritize what to rank
  for first. Trigger on: "keyword research", "what keywords should we target",
  "find keywords for this topic", "keyword gap analysis", "search volume for X",
  "prioritize our keyword list", or "what are people searching for".
  Pairs with `serp-analysis`, `content-strategy`, and `topical-authority`.
metadata:
  version: 0.1.0
---

# Keyword Research

This skill builds a **complete, intent-mapped keyword plan** — from a handful of seed
terms to a prioritized set organized by intent, difficulty, and business value. Keyword
research is not a list-building exercise; it is the foundation of every content and
optimization decision. A keyword without a mapped intent is just a word.

See [references/intent-and-clustering-examples.md](references/intent-and-clustering-examples.md) for worked intent reads and a full clustering example.

## When to use this skill

- Starting a new SEO engagement and needing a keyword target list.
- Expanding content beyond what is already ranking (gap analysis).
- Building a content calendar and needing keyword-to-content mapping.
- Evaluating keyword difficulty before committing to a topic.
- Identifying quick-win opportunities (ranking position 4–15 with high volume).
- Auditing an existing keyword list for intent mismatches.

## Before you start

Read `seo-foundation.md` if it exists. Pull the seed keywords, audience personas, and
competitor list from there. If it is missing, use the **seo-foundation** skill first, or
capture a minimal context (business category, top 5 seed keywords, primary audience) at
the start of this session.

## Research methods

Use as many as apply to the engagement. Start with the methods that produce the highest
signal-to-noise ratio for the business type.

**1. Seed expansion**
Enter 3–10 seed keywords into a tool (a keyword research tool, e.g. Google Keyword Planner).
Review the "keyword ideas," "related terms," and "questions" reports. Export candidates.

**2. Competitor keyword gap**
Enter the top 3–5 SEO competitors (those ranking for core terms) into a keyword gap
tool. Find keywords competitors rank in the top 10 for that the site does not yet rank
for. These are proven-demand, winnable gaps.

**3. Google Search Console mining**
In GSC Performance > Queries, filter by position 4–20 and impressions > 100. These are
pages already visible but underperforming — the fastest SEO wins available. Export the
full query list.

**4. SERP autocomplete & People Also Ask**
Search seed terms in Google. Record autocomplete suggestions (append A–Z), "People Also
Ask" expansions, and "Related searches" at the bottom of the SERP. These reflect real
search behavior.

**5. Community & forum mining**
Reddit (r/[niche]), Quora, Facebook Groups, industry forums — search for common
questions and recurring topics. These produce question-format long-tail keywords that
match conversational search behavior.

**6. Customer vocabulary sourcing**
Pull language from customer reviews, support ticket subjects, sales call notes, and
customer interview transcripts. The words customers use to describe their problem are
often better keywords than industry jargon.

## Intent classification

Classify every keyword before recommending content for it. Intent mismatches are the
most common reason optimized pages fail to rank.

| Intent type | What the user wants | Correct content type |
|---|---|---|
| **Informational** | Learn something | Blog post, guide, explainer, FAQ |
| **Commercial investigation** | Compare options, read reviews | Comparison page, "best X" list, review |
| **Transactional** | Buy, sign up, download, book | Product page, pricing page, landing page |
| **Navigational** | Find a specific site or page | Homepage, brand page (rarely targetable) |

**How to detect intent:** Look at what Google already ranks in the top 5. If the top
results are all blog posts, the intent is informational regardless of what you would
prefer to rank. Never fight the dominant SERP format.

## Prioritization framework

Score each candidate keyword on four dimensions:

| Dimension | Signal | Weight |
|---|---|---|
| **Business value** | Would ranking for this drive leads, sales, or qualified traffic? | High |
| **Search volume** | Monthly searches (from tool data). Use as a directional guide, not gospel. | Medium |
| **Keyword difficulty (KD)** | Estimated competition (0–100 scale). Under 30 = attainable for most sites; 30–60 = competitive; 60+ = requires strong authority | High |
| **Current position** | Position 4–20 = quick win (optimize existing page); position 21–50 = mid-term; position 51+ = long-term or new content needed | High |

**Quick-win filter:** Volume > 100/mo + KD ≤ 40 + current position 4–20 = highest
priority. Act on these first.

**Long-term bets:** High business value + high difficulty = worth targeting with a
content cluster investment over 6–12 months. Do not expect results in 30 days.

## Keyword clustering

Group keywords by search intent before assigning them to pages. Two rules:

1. **One primary keyword per page.** Supporting keywords (semantic variants, related
   entities) live on the same page but one intent/topic wins.
2. **Cluster by SERP similarity, not semantic similarity.** Two keywords can be
   semantically related but return completely different SERPs — they belong on separate
   pages. Use a keyword-clustering tool to cluster by SERP overlap.

Label each cluster: Primary (pillar page), Supporting (cluster page), or Quick Win
(optimize existing page).

## Negative keywords

Identify and flag keywords to avoid:
- Zero or near-zero volume (< 10/mo) with no strategic justification.
- Keywords so broad that intent is impossible to serve (e.g., "insurance").
- Keywords that would attract the wrong audience (wrong industry, wrong geography,
  wrong buyer stage).
- Keywords with high difficulty that the site has no realistic authority to rank for
  in the near term.

## Output format

Deliver a keyword plan containing:

1. **Priority keyword table** — keyword, monthly volume, KD, intent, current position,
   recommended action (new content / optimize existing / quick win), and priority tier.
2. **Keyword clusters** — groups of related keywords mapped to a single page or content
   piece, with the primary keyword and intent for each cluster.
3. **Quick wins list** — the top 10 opportunities with the highest expected traffic
   impact for minimal investment.
4. **Gap keywords** — keywords competitors rank for that the site doesn't; marked as
   content opportunities.
5. **Notes on methodology** — what tools and sources were used; any data limitations.

Tag any assumption with `(assumption)` where data was unavailable.

## Tool notes

- a keyword research tool is the primary source.
- Google Keyword Planner volume data is directional; ranges are wide — cross-reference
  with another keyword tool for accuracy.
- GSC query data is the most reliable source for the site's own current performance.
- Keyword difficulty scores vary by tool and are estimates — verify with a manual SERP
  scan for highly competitive terms.

See [../../references/seo-tools-reference.md](../../references/seo-tools-reference.md)
for tool context.

## Template

Map keywords in [templates/keyword-map-template.md](templates/keyword-map-template.md) — cluster → intent → target URL, with a prioritization scorecard.

## Common pitfalls

- **Chasing volume over intent.** A 10k-volume term that never converts is worth less than a 200-volume term with clear buying intent.
- **Targeting head terms a low-authority site cannot realistically rank for** while ignoring the long-tail where the winnable opportunities are.
- **Treating tool volumes as truth.** Provider numbers are modeled estimates and disagree with each other; use them for relative comparison, not absolute promises.
- **Building a flat keyword list instead of clustering by intent,** which leads to thin pages and keyword cannibalization.
- **Skipping live-SERP intent validation.** The same keyword can be informational one quarter and commercial the next — confirm before committing content.

> Keyword volumes and difficulty scores are vendor estimates, not facts — present them as ranges and never guarantee a ranking outcome.

## Related Skills

- **seo-foundation** — provides seed keywords, audience, and competitor context.
- **serp-analysis** — analyzes the SERP landscape for priority keywords.
- **seo-competitive-analysis** — competitor keyword gap analysis in depth.
- **content-strategy** — turns the keyword plan into a content architecture.
- **content-briefs** — uses keyword clusters to create individual content briefs.
- **topical-authority** — maps keyword coverage to topical depth requirements.
