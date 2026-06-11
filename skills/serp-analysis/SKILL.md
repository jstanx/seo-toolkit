---
name: serp-analysis
description: >-
  Analyze search engine results pages for any keyword or keyword set — SERP features
  present, dominant content formats, competitor rankings, click-through rate
  opportunities, title and meta description optimization, featured snippet candidacy,
  and intent signals. Works for any business type and any keyword category. Use when
  the request is to understand what ranks and why, identify SERP features to win,
  optimize title tags for CTR, analyze a specific SERP, find featured snippet
  opportunities, or determine why a competitor outranks. Trigger on: "what ranks for
  this keyword", "SERP analysis", "why does X outrank us", "optimize our title tag",
  "how to win a featured snippet", "what SERP features appear for this query",
  or "analyze the search results for this term".
  Pairs with `keyword-research`, `featured-snippet-optimization`, and `content-briefs`.
metadata:
  version: 0.1.0
---

# SERP Analysis

This skill decodes **what Google actually shows for a query and why** — identifying the
dominant content formats, SERP features, competitor positioning, and the gap between
what a site currently shows and what would maximize clicks. SERP analysis is the fastest
way to understand search intent (Google's ranking choices reveal it) and identify the
exact format and quality bar a page must meet to compete.

See [references/serp-features-catalog.md](references/serp-features-catalog.md) for every common SERP feature — what triggers it, who it favors, and how to win or defend it.

## When to use this skill

- Before creating new content for a target keyword (understand what already ranks).
- When a page ranks but has low CTR (title/meta optimization).
- When diagnosing why a well-optimized page isn't ranking (SERP format mismatch).
- To identify featured snippet, People Also Ask, or other SERP feature opportunities.
- To understand the competitive landscape for a keyword before investing content effort.
- When building a content brief and needing to set the quality bar.

## Before you start

Identify the target keyword or keyword set. Read `seo-foundation.md` for the priority
keyword list and competitor context, if available.

## What to analyze in a SERP

**Step 1: Determine the dominant intent and content format**
Look at the top 5–10 organic results. What type of content consistently appears?
- Blog post / article → informational or commercial investigation
- Product pages → transactional
- Category / listing pages → commercial or transactional
- Homepages → navigational or branded
- Comparison / "best X" pages → commercial investigation
- Video results → instructional or entertainment

The dominant format is Google's implicit instruction for what to create. A product page
will not outrank blog posts for an informational query, regardless of optimization.

**Step 2: Identify SERP features present**
Note which features occupy space above and around organic listings:

| Feature | What triggers it | How to target it |
|---|---|---|
| **AI Overview** | Informational queries with clear answers | Structured, direct content; E-E-A-T signals; FAQ and How-To schema |
| **Featured snippet** | Direct-answer queries | 40–60 word direct answer immediately after the question heading |
| **People Also Ask** | Question-format queries | FAQ sections matching PAA questions; Q&A schema |
| **Local pack (3-pack)** | Location-intent queries | Google Business Profile; local citations; LocalBusiness schema |
| **Image pack** | Visual-intent queries | Alt text; descriptive filenames; image schema; unique images |
| **Video carousel** | "How to", tutorial, entertainment queries | YouTube optimization; VideoObject schema |
| **Shopping (Product Listing Ads)** | Commercial product queries | Google Merchant Center (paid); Product schema (organic) |
| **News / Top Stories** | Time-sensitive or news queries | NewsArticle schema; Google News inclusion; freshness |
| **Knowledge Panel** | Brand/entity queries | Entity optimization; Wikipedia; sameAs schema |
| **Sitelinks** | Branded or navigational queries | Clear site architecture; internal linking |

**Step 3: Analyze competitor title tags and meta descriptions**
For each top-ranking result:
- What pattern do title tags follow? (Year? Number? Question? Power word? Brand suffix?)
- What emotional or functional angle do descriptions use?
- What CTR signals (numbers, brackets, power words) appear consistently?
- Are titles truncated or fully displayed?

Patterns that appear in 3+ top-10 results are signals, not coincidence.

**Step 4: Assess content depth and format**
For the top 3 ranking pages:
- Approximate word count (browser dev tools or any word-count tool)
- Heading structure (H2/H3 topics covered)
- Content elements used (tables, bullet lists, FAQs, videos, images, tools)
- Schema markup present (right-click → "View page source" or Google Rich Results Test)
- Publishing/update date (freshness signal for the query)
- Author/E-E-A-T signals visible on the page

This reveals the content quality bar needed to compete.

**Step 5: Check SERP real estate distribution**
Estimate how much space paid ads, AI Overviews, and other features take before organic
listings appear. For heavily featured-up SERPs, assess whether organic ranking alone
will drive meaningful traffic or whether SERP feature capture is required.

## CTR optimization guidance

Organic click-through rate falls steeply with position: position 1 takes the large
majority of clicks, positions 2–3 a meaningful but much smaller share, and results below
the fold compete for what's left. SERP features compress this further — a featured snippet
or AI Overview can absorb clicks that would otherwise reach position 1.

Don't rely on a generic curve. Pull this site's **actual CTR by position** from Search
Console (Performance → filter by query or page); real CTR varies widely by query, intent,
brand strength, and how feature-heavy the SERP is.

CTR improvement tactics — in priority order:

1. **Front-load the primary keyword** in the title tag (first 3 words if possible).
2. **Add a power word or number** ("Ultimate", "Complete", "7 Ways", "[Year] Guide").
3. **Match the title to dominant intent** — informational queries respond to "how to"
   and "guide"; commercial to "best" and "review"; transactional to "buy" and pricing.
4. **Write meta descriptions that sell the click** — 150–160 chars, direct value
   proposition, call to action ("Learn", "See", "Get"), include secondary keywords
   naturally.
5. **Use brackets or parentheses** in titles to signal content type: [Guide], [Video],
   [Checklist], [Free Template].
6. **Target the featured snippet** for question queries — winning position zero puts your
   answer above the standard #1 listing and captures clicks before users scroll to it.

## Featured snippet targeting

Target featured snippets for queries where:
- The query is a direct question or starts with "how", "what", "why", "when", "best"
- A snippet is already showing (verify the SERP — Google only grants one)
- The site already ranks in the top 10 for the query (snippet selection almost always
  comes from top-10 results)

**Snippet formats and how to target each:**

| Format | Trigger | How to structure content |
|---|---|---|
| **Paragraph** | Definition, explanation queries | 40–60 word direct answer immediately after an H2 matching the query |
| **Numbered list** | "How to", "steps", ranked lists | Numbered list with clear step headers; ≤8 items |
| **Bulleted list** | "Types of", "examples of" queries | Bulleted list; Google may truncate at 8 items |
| **Table** | Comparison, data, "best X for Y" queries | Clean HTML table; column headers as data labels |
| **Video** | "How to" with visual steps | YouTube video with chapters; VideoObject schema |

## Output format

For each keyword analyzed:

1. **SERP overview** — dominant content format, features present, approximate feature
   coverage (what percentage of above-the-fold real estate is features vs. organic).
2. **Intent verdict** — what the SERP tells us about dominant search intent.
3. **Content format recommendation** — what type of page to create or how to reshape
   an existing page.
4. **Quality bar** — estimated word count, heading topics, content elements needed to
   compete with top-3 results.
5. **CTR opportunity** — if the site already ranks but CTR is below benchmark, specific
   title/meta recommendations.
6. **SERP feature opportunities** — which features are available to target and what is
   required to capture them.
7. **Competitor content gaps** — topics or subtopics the top results handle poorly that
   represent a differentiation opportunity.

## Common pitfalls

- **Analyzing from a personalized, logged-in browser.** Use incognito plus the target location, or both rankings and features will be skewed.
- **Reading only positions 1–3** and missing the dominant content format and the SERP features that actually capture the clicks.
- **Assuming your page type can win a mismatched SERP** — a product page rarely wins an informational query, and vice versa. Match the dominant intent or don't compete.
- **Trusting a single snapshot.** SERPs are volatile; re-check before committing real content resources.
- **Calling a featured snippet or AI Overview "winnable" without confirming your page is in the top 10** — that is the eligibility pool snippets are drawn from.

## Related Skills

- **keyword-research** — identifies which keywords to analyze.
- **on-page-optimization** — applies title tag and meta description improvements.
- **featured-snippet-optimization** — deep playbook for winning position zero.
- **content-briefs** — uses SERP analysis as the foundation of each brief.
- **seo-competitive-analysis** — broader competitor ranking and gap analysis.
