---
name: on-page-optimization
description: >-
  Optimize individual pages for organic search — title tags, meta descriptions, H1 and
  heading structure, keyword placement, content formatting, URL slugs, image alt text,
  and click-through rate optimization. Works for any page type and any CMS. Use when the
  request is to optimize a page for SEO, write or improve a title tag, improve meta
  descriptions, fix heading structure, optimize an existing page's content, improve CTR
  from search results, or improve on-page SEO signals. Trigger on: "on-page SEO",
  "optimize this page", "title tag optimization", "meta description", "heading structure",
  "keyword placement", "improve click-through rate", "on-page SEO audit",
  or "optimize this blog post slash landing page slash product page".
  Pairs with `serp-analysis`, `schema-markup`, and `featured-snippet-optimization`.
metadata:
  version: 0.1.0
---

# On-Page Optimization

This skill optimizes **individual pages for organic search performance** — every
element from the title tag to the body copy that signals to search engines what a page
is about and to users whether it is worth clicking. On-page SEO is the foundation of
content performance; it does not substitute for good content, but it maximizes the
ranking potential of the content that exists.

See [references/title-meta-patterns.md](references/title-meta-patterns.md) for title and meta patterns by page type, with before/after examples.

## When to use this skill

- A new page has been created and needs on-page optimization before publication.
- An existing page ranks but has a lower CTR than expected for its position.
- A page has been written but not yet optimized for a target keyword.
- A keyword research exercise has identified a priority keyword and a matching page
  exists but is not ranking for it.
- Bulk on-page audit reveals duplicate title tags, missing meta descriptions, or
  generic H1s across many pages.

## Before you start

Identify the target keyword and the page URL. Run a SERP analysis (**serp-analysis**
skill) on the target keyword to understand the dominant intent and what competing pages
look like. On-page optimization without SERP context often produces content in the wrong
format for the query.

## Title tag optimization

The title tag is the blue link in search results and the single strongest on-page
ranking signal. It is also the primary CTR driver.

**Technical requirements:**
- Length: 50–60 characters (under ~580px display width). Longer titles are truncated
  in SERPs with an ellipsis (…) — critical information after the cut point is invisible.
- One per page. Duplicate titles across pages confuse crawlers and dilute ranking signals.
- Appears in the `<title>` tag in `<head>`, not in an H1 or body element.

**Copy requirements:**
- **Primary keyword near the front** — Google weights keyword position in the title.
  Aim for the primary keyword in the first 3–4 words.
- **Unique value proposition** — why click this result over the other 9? Include a year,
  a number, a power word, or a unique angle ("Complete Guide", "[Year] Update", "8 Steps").
- **Match search intent** — informational queries: "How to X", "What is Y". Commercial
  queries: "Best X for Y". Transactional: include a product name or clear action.
- **Brand suffix (optional)** — " | Brand Name" or " — Brand Name" at the end. Adds
  authority for known brands; omit if it pushes the primary keyword past the display limit.

**CTR-boosting patterns:**
- Numbers: "7 Ways to...", "The 12 Best..."
- Year: "...([Year] Guide)"
- Brackets: "[Template]", "[Checklist]", "[Video]"
- Power words: "Ultimate", "Complete", "Free", "Proven"
- Question: "What Is X? The Complete Answer"

**Google often rewrites titles.** Rewrites happen when the title is
stuffed, misleading, or doesn't match the page content. The best defense: write accurate,
descriptive titles that genuinely reflect what is on the page.

## Meta description optimization

The meta description is the grey snippet below the title in search results. It is not
a direct ranking factor, but it heavily influences CTR.

**Technical requirements:**
- Length: 150–160 characters. Longer descriptions are truncated.
- One per page. Google rewrites descriptions even more often than it rewrites titles.
- Appears in `<meta name="description" content="...">`.

**Copy requirements:**
- **Expand on the title** — the title hooked the click; the description seals it.
  Provide the value proposition in full.
- **Include the primary keyword** — Google bolds the keyword in descriptions when it
  matches the search query, making the snippet more visible.
- **End with a call to action** — "Learn how", "See the full list", "Get started today".
- **Match the page content** — writing a description that overpromises and the page
  underdelivers increases bounce rate.

## H1 and heading structure

**H1:**
- One per page. The H1 is the page's main topic statement for both users and crawlers.
- Should contain the primary keyword (can be a natural variation of the title tag).
- Does not need to be identical to the title tag — variety helps.
- Should be the first prominent text element on the page.

**H2–H6 hierarchy:**
- H2s are the main section headers. Each should cover a distinct sub-topic.
- H3s are subsections of H2 sections. H4+ for deeper nesting (use sparingly).
- Include secondary keywords and semantic variants naturally in H2s and H3s.
- Do not use heading tags for styling — use them only to mark up logical content hierarchy.

**Common mistakes:**
- Multiple H1s on one page (CMS theme bug — verify in source code).
- Jumping heading levels (H2 → H4 skipping H3).
- Using H2s for styling (e.g., a decorative divider styled as H2).
- Repeating the same H2 with slightly different phrasing (use one clear section header).

## Keyword placement and semantic coverage

**Placement guidelines:**
- Primary keyword: in the title tag, H1, meta description, first 100 words of the page,
  and at least one H2. Do not force repetition.
- Secondary keywords: naturally throughout the body text, in H2–H3 headings where
  relevant, and in image alt text.
- Entities and related terms: include the concepts, people, places, and brands that
  naturally surround the topic. Google's understanding of content is semantic, not
  keyword-match.

**Keyword density:** Not a metric to optimize. Write naturally. If keyword stuffing
is visible to a human reader, it is too much. There is no "2%" target.

**LSI keywords (Latent Semantic Indexing):** A loose term for related terms and
co-occurring phrases. Natural writing about a topic automatically includes these; the
important thing is to cover the topic comprehensively, not to add a checklist of terms.

## URL slug optimization

- Include the primary keyword in the URL slug.
- Short, descriptive, lowercase, hyphens between words.
- Remove stop words (a, the, and) where meaning is preserved.
- Avoid dates in URLs for evergreen content (makes them appear outdated and harder to
  update without a redirect).
- Match the URL to the title/H1 topic — a mismatch signals to Google that the URL
  and content may not be aligned.

Example: `/keyword-research-guide` not `/blog/2024-01-15-how-to-do-keyword-research-in-2024`

**Do not change working URLs** for existing pages that already rank unless there is a
strong architectural reason. URL changes require 301 redirects and take time to
re-establish ranking. The risk of a URL change almost always exceeds the benefit of
a "cleaner" URL.

## Content formatting for SEO

**Readability improves engagement, which correlates with rankings:**
- Short paragraphs: 2–4 sentences. Long blocks of text have high "wall of text" bounce.
- Use bullet points and numbered lists for enumerable items. These are strong featured
  snippet candidates.
- Bold key terms and phrases — helps scanners and may influence featured snippet
  selection for emphasized content.
- Include a table of contents with anchor links for long-form content (guides, tutorials).
  This can create "sitelink" extensions in SERPs.
- Include an FAQ section for common questions related to the topic — strong People Also
  Ask and featured snippet signals.

## Output format

For each page optimized:

1. **Title tag** — proposed title with character count; explanation of changes.
2. **Meta description** — proposed description with character count; CTR angle chosen.
3. **H1 and heading structure** — proposed H1; overview of H2 section structure.
4. **Keyword placement notes** — where primary and secondary keywords appear; any
   over-optimization to remove.
5. **URL slug** — current vs. recommended (if change is warranted).
6. **Content formatting recommendations** — specific formatting improvements.
7. **CTR projection** — rough expectation of CTR improvement from title/meta changes.

For bulk audits, deliver a table: page URL | current title | current meta | issue | fix.

## Common pitfalls

- **Writing to a keyword-density target.** Modern ranking models read meaning, not repetition; stuffing reads as spam.
- **Title tags written for the algorithm, not the click.** A keyword-perfect title with no reason to click loses to a better-written competitor.
- **Duplicate or templated titles and metas across many pages,** wasting the single biggest CTR lever at scale.
- **Multiple H1s or headings used for styling** instead of document structure, muddying the page's topic signals.
- **Over-optimizing for the keyword and ignoring the actual intent** the page must satisfy.

## Related Skills

- **serp-analysis** — SERP format and intent analysis that informs on-page decisions.
- **content-briefs** — content structure that on-page optimization acts on.
- **schema-markup** — structured data that enhances SERP appearance.
- **featured-snippet-optimization** — deeper guidance for position zero targeting.
- **image-seo** — alt text as part of on-page optimization.
- **content-audit-refresh** — on-page optimization as part of content refresh.
