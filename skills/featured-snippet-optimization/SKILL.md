---
name: featured-snippet-optimization
description: >-
  Win Google featured snippets and SERP features — position zero optimization, People
  Also Ask answers, AI Overview candidacy, knowledge panel content, and SERP feature
  strategy across paragraph, list, table, and video formats. Works for any content type
  and any keyword category. Use when the request is to win featured snippets, get in
  position zero, optimize for People Also Ask, capture SERP features, increase SERP
  visibility without moving up in rankings, target AI Overviews, or maximize SERP
  real estate. Trigger on: "featured snippet", "position zero", "People Also Ask",
  "SERP features", "AI Overview optimization", "how to get the snippet",
  "win position zero", or "SERP feature strategy".
  Pairs with `serp-analysis`, `on-page-optimization`, and `schema-markup`.
metadata:
  version: 0.1.0
---

# Featured Snippet Optimization

This skill captures **SERP features that sit above and around standard organic listings**
— featured snippets (position zero), People Also Ask boxes, and AI Overview citations.
As more searches are answered directly on the results page, capturing these features is
often more valuable than climbing from position 3 to position 1 in the standard organic
results.

## When to use this skill

- Identifying which queries the site can win featured snippets for.
- Optimizing existing pages to capture featured snippets for queries they already rank
  for in the top 10.
- Targeting People Also Ask boxes for bottom-of-snippet Q&A coverage.
- Structuring content to be cited in Google AI Overviews.
- Building a zero-click SERP strategy where brand visibility matters even without clicks.
- Improving organic CTR by winning additional SERP real estate.

## Before you start

Identify the target keywords or queries. For featured snippet targeting, the page must
already rank in the top 10 for the query — Google almost never grants a featured snippet
to a page ranking below position 10. Use GSC or a rank tracker to confirm.

## Featured snippet types and how to win each

### Paragraph snippets (most common)

Triggered by: definition queries ("what is X"), explanation queries ("how does X work"),
direct questions ("why does X happen").

**How to win:**
1. Add a concise, direct answer (40–60 words) in the first paragraph after the H2 that
   matches or closely mirrors the query.
2. The answer should be a complete, standalone sentence or two — it will be displayed
   without surrounding context.
3. Do not start with "I" or the brand name. Start with the subject of the question.
4. Use plain, factual language. No marketing language.

**Example structure:**
```
## What Is Keyword Research?

Keyword research is the process of identifying the words and phrases people use in
search engines when looking for information, products, or services related to your
topic. It informs content strategy, SEO prioritization, and audience understanding.
```

The bolded answer block (40–57 words) is what Google extracts as the snippet.

### Numbered list snippets

Triggered by: "how to" queries, "steps to" queries, ranked lists ("best X for Y").

**How to win:**
- Use a numbered list (HTML `<ol>`) immediately after the section header.
- Keep each step short (10–25 words) — the snippet displays the list item text.
- Front-load the key action in each step.
- Aim for 5–8 steps (Google typically shows 5–8 items in list snippets).
- Include a bold H2 or H3 matching the query.

### Bulleted list snippets

Triggered by: "types of X", "examples of X", "X options" queries.

**How to win:**
- Use an unordered list (HTML `<ul>`) after the heading.
- Each bullet: one item, concisely described. Start with the item name (often bolded).
- 5–8 items optimal (Google may show fewer if items are long).
- The heading (H2 or H3) should mirror the query phrasing closely.

### Table snippets

Triggered by: comparison queries, "best X for Y" queries, data queries ("average X
by Y"), "X vs. Y" queries.

**How to win:**
- Use a clean HTML `<table>` with a `<thead>` and `<tbody>`.
- Column headers should be the comparison dimensions.
- Keep cells concise — Google truncates long cell content.
- Place the table directly below a heading matching the query.
- Tables are also strong AI Overview candidates for comparison content.

### Video snippets (video carousel)

Triggered by: "how to" queries, tutorial queries, product demonstrations.

**How to win:**
- Publish a YouTube video on the topic.
- Optimize the video title to match the query.
- Add VideoObject schema to the page embedding the video.
- Video chapters (timestamps with labels in the description) enable in-snippet chapter
  navigation.

## People Also Ask (PAA) optimization

PAA boxes appear on most informational queries. Capturing PAA positions extends SERP
real estate beyond the primary organic listing.

**Strategy:**
1. Research the PAA questions for your target keyword (they appear in live SERP; also
   pull via a People-Also-Ask research tool).
2. Add a FAQ section to the page with these questions as H3 headings.
3. Directly below each question H3, add a 30–50 word direct answer.
4. Apply FAQPage schema markup to the FAQ section.
5. Cover 3–6 PAA questions per page (covering all is rarely necessary).

**PAA questions to prioritize:**
- Questions already answered by the page content (minimal new work)
- Questions showing high volume as a keyword on their own
- Questions representing deeper funnel intent (for conversion pages)

## AI Overview candidacy

Google AI Overviews synthesize content from multiple web sources. Being cited in an
AI Overview delivers brand visibility even in zero-click searches.

**What makes content AI Overview-friendly:**
- Structured, clear prose that extracts cleanly as a standalone answer.
- Strong E-E-A-T signals on the page and domain.
- Factual accuracy — AI Overviews avoid citing content with contested or inaccurate claims.
- Schema markup (Organization, Article, FAQPage) that confirms entity relationships.
- Content that is already ranking in the top 5 organically (primary selection pool).

The same content structure that wins featured snippets is the structure Google's AI uses
for overview synthesis. Featured snippet optimization and AI Overview optimization are
the same effort, applied to the same pages.

## SERP feature audit workflow

1. **Identify snippet opportunities:**
   - In GSC Performance: filter by query type (questions); note queries where the site
     ranks 2–10 and a snippet is present. These are "steal the snippet" opportunities.
   - In a rank tracker: filter for "Featured Snippet" column = competitor
     (not you); these are wins to pursue.

2. **Score each opportunity:**
   - Already ranking in top 10 for this query? (Required)
   - Is a snippet already showing? (Required — only one snippet per query)
   - Is the snippet from a weak or thin source? (Opportunity)
   - Is the site's current page structured for the snippet format? (If not, this is the fix)

3. **Apply structural fixes to target pages.**

4. **Monitor:** Check GSC weekly. Featured snippet changes can happen within 1–2 weeks
   of content updates for crawled pages.

## Zero-click strategy

Featured snippets, PAA, and AI Overviews are zero-click formats — the user often gets
their answer without visiting any site. For a zero-click SERP strategy:

- **Accept that some informational queries will not drive clicks** — your brand appearing
  in the answer is still valuable for awareness, brand association, and downstream
  branded search.
- **Focus on assisted conversions** — a zero-click impression that leads to a branded
  search 30 minutes later still has business value. Measure branded search volume trends
  as a proxy.
- **Prioritize featured snippets where the snippet is a teaser, not the full answer** — a
  snippet that shows the first 3 of 10 steps, with "See all steps at..." still drives
  clicks.

## Output format

1. **Snippet opportunity list** — queries where the site ranks 2–10, a snippet is
   present, and there is an opportunity to steal it. Prioritized by volume.
2. **PAA coverage map** — PAA questions for each priority keyword; how many the site
   currently answers vs. could add.
3. **Structural fixes** — for each target page: what heading, copy, and formatting
   changes to make for each target snippet format.
4. **Schema additions** — FAQPage schema markup to implement.
5. **AI Overview readiness assessment** — which pages are well-structured for AI
   Overview citation and which need structural improvements.

## Common pitfalls

- **Chasing snippets for pages not yet in the top 10** — Google almost never draws a featured snippet from below page one.
- **Burying the 40–60 word answer below a warm-up** instead of placing it immediately under the matching heading.
- **Optimizing the wrong format** — writing a paragraph when the SERP awards a table or numbered list for that query.
- **Winning a snippet that fully answers the query** and then being surprised by the zero-click drop; choose snippets that tease, not complete.
- **Bolting FAQ schema onto content that isn't genuinely Q&A** to chase rich results, risking a structured-data manual action.

## Related Skills

- **serp-analysis** — identifies SERP features for any keyword before content work.
- **on-page-optimization** — heading structure and copy optimization for snippets.
- **schema-markup** — FAQPage and HowTo schema for rich results.
- **content-briefs** — includes snippet targeting as a required brief section.
- **content-audit-refresh** — adding snippet structure during content refreshes.
