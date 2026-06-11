---
name: content-briefs
description: >-
  Create comprehensive SEO content briefs for writers — covering target keyword,
  search intent, recommended structure, headings, word count, competitor analysis,
  E-E-A-T requirements, SERP feature opportunities, internal link targets, and
  differentiation angle. Works for any content type. Use when the request is to create
  a content brief, write a brief for a blog post or article, plan the structure of a
  page, prepare a brief for a writer, or define what a piece of content needs to
  include to rank. Trigger on: "content brief", "write a brief for this topic",
  "article outline", "what should this page include to rank", "blog post structure",
  "briefing a writer", "content outline for SEO", or "page structure for this keyword".
  Pairs with `serp-analysis`, `keyword-research`, and `eeat-optimization`.
metadata:
  version: 0.1.0
---

# Content Briefs

This skill creates **detailed SEO content briefs** that give writers — human or AI — a
complete picture of what a piece of content must include to rank for its target keyword.
A good brief eliminates guesswork, prevents intent mismatch, and sets the quality bar.
A bad brief produces content that gets published but never ranks.

## When to use this skill

- Planning a new piece of content and needing to brief a writer (internal or external).
- Using AI to generate content and needing to provide structured guidance.
- Building a content calendar and wanting briefs ready before the writing phase.
- Ensuring content consistency across a team of multiple writers.
- Creating high-stakes commercial or pillar content where ranking is critical.

## Before you start

You need: the target keyword, the intended content type (blog post, guide, product page,
etc.), and the target audience persona. Run the **serp-analysis** skill on the target
keyword if you haven't already — the SERP defines the format requirements.

Read `seo-foundation.md` for audience, brand voice, and constraints.

## Brief components

A complete content brief includes all of the following:

---

### 1. Content overview

- **Target keyword:** The primary keyword this piece targets
- **Content type:** Blog post / Guide / Comparison / Case study / Landing page / other
- **Content cluster:** Which topic cluster does this support?
- **Word count target:** Based on SERP analysis of top 3 results (match their depth,
  don't pad with fluff). Typical ranges: 800–1,200 for supporting cluster articles;
  2,000–3,500 for guides; 3,000–5,000 for pillar pages.
- **Target persona:** Which audience segment is this for?
- **Funnel stage:** Awareness / Consideration / Decision
- **Publication date target:**

---

### 2. Search intent and SERP analysis

- **Dominant intent:** Informational / Commercial / Transactional
- **Dominant content format in SERP:** (Blog post / Comparison / Product page / etc.)
- **SERP features present:** Featured snippet? People Also Ask? Video? Local pack?
- **What Google is rewarding for this query:** (e.g., step-by-step guides with numbered
  lists; comparison tables; definition-first structure; personal experience)
- **Top 3 competing pages:** Brief summary of each — word count, H2 topics, unique angle

---

### 3. Recommended structure

The heading skeleton that the brief recommends — the bones of the piece. Based on
SERP analysis and keyword research.

```
H1: [Primary keyword + value proposition]
H2: Introduction framing or context (often not labeled)
H2: [Primary subtopic 1]
  H3: [Sub-point]
  H3: [Sub-point]
H2: [Primary subtopic 2]
H2: [Primary subtopic 3]
H2: FAQ Section
  H3: [Common question 1]
  H3: [Common question 2]
H2: Conclusion / Summary
```

Note: This is a recommendation, not a rigid prescription. Writers can adapt the
structure as long as they cover the required topics.

---

### 4. Required topics and keywords

Topics the piece must cover to be complete (based on PAA boxes, competitor coverage,
and keyword research):

| Topic / section | Why it matters | Secondary keywords to include |
|---|---|---|
| [Topic 1] | [Reason] | [keyword, keyword] |
| [Topic 2] | [Reason] | [keyword, keyword] |

**Keywords to include naturally in the body:**
- Primary: [keyword] (in H1, first 100 words, at least one H2)
- Secondary: [keyword 2], [keyword 3], [keyword 4]
- Semantic/related: [entity 1], [entity 2], [related term 1]

---

### 5. E-E-A-T requirements

Specific requirements to demonstrate Experience, Expertise, Authoritativeness, and
Trustworthiness for this topic:

- **Experience signals needed:** (firsthand examples, personal testing data, case studies,
  original screenshots, before/after results, etc.)
- **Expertise signals needed:** (credentials to mention, sources to cite, research to
  reference, expert perspective needed)
- **Trust signals needed:** (disclosure requirements, accuracy review needed, outbound
  citations needed, author bio requirements)
- **YMYL classification:** Yes / No — if yes, specify extra requirements

---

### 6. Differentiation angle

**What this piece must say that the top-3 results don't:**
- [Unique angle, original data, counter-intuitive insight, or specific experience]

**Information gain opportunity:**
- [What gap exists in current results that this piece fills]

Without a differentiation angle, the piece is unlikely to outrank established pages.

---

### 7. SERP feature opportunities

- **Featured snippet target:** Yes / No. If yes: what format (paragraph / list / table)?
  Where in the piece should the optimized snippet appear?
- **People Also Ask coverage:** List the PAA questions the piece should answer (based
  on current SERP).
- **Schema markup:** What schema types should be applied? (Article, FAQPage, HowTo, etc.)

---

### 8. Title tag options

3 title tag options for the editor/writer to choose from:
1. [Option 1 — 55–60 chars]
2. [Option 2 — 55–60 chars]
3. [Option 3 — 55–60 chars]

---

### 9. Meta description

1–2 meta description options (150–160 chars each):
1. [Option 1]
2. [Option 2]

---

### 10. Internal links to include

Specific pages to link to from this piece:

| Link to | Anchor text suggestion | Where in the piece |
|---|---|---|
| [Page URL / title] | [Anchor text] | [H2 section] |

**Links TO this piece that should be added after publication:**
- [Page URL / title] — add a link using anchor "[suggested anchor text]"

---

### 11. Brand voice and constraints

- **Tone:** [Professional / Conversational / Technical / etc.]
- **Restricted terms / claims:** [Any brand constraints]
- **Required disclaimers:** [If YMYL topic — specify]
- **Outbound citation requirements:** [Must cite authoritative sources; no citing competitors]
- **Word/phrase to avoid:** [If any]

---

## Output format

Produce the complete brief in the template structure above. For each section, be specific:
a brief that says "cover keyword research" is not useful; a brief that says "cover 5
keyword research methods — specifically: GSC mining (position 4–20), competitor gap via
a keyword tool, community research on Reddit, Google Autocomplete, and customer vocabulary from
support tickets" is useful.

## Scaling briefs

For high-volume content programs, brief creation can be templated:
- Build a master brief template per content type (guide brief template, comparison brief
  template, product page brief template).
- Fill in the variable sections (keyword, SERP analysis, heading structure) per piece.
- Use AI assistance for the SERP analysis and heading structure — but always review the
  output before handing to writers.

## Template

Start from [templates/content-brief-template.md](templates/content-brief-template.md) — a fill-in-the-blanks brief covering all sections below.

## Common pitfalls

- **Briefs that are a keyword list plus a word count** — they produce content that matches the SERP but never beats it.
- **Specifying length but not the differentiation angle** or the unique evidence the piece must add.
- **Omitting intent and SERP format,** so the writer guesses at structure and misses snippet/PAA opportunities.
- **No E-E-A-T direction** (author, firsthand experience, sources), leaving the piece indistinguishable from AI filler.
- **Over-prescribing every sentence** and starving the writer of room for genuine expertise and voice.

## Related Skills

- **serp-analysis** — SERP analysis that feeds into brief section 2.
- **keyword-research** — target keyword and secondary keyword data for section 4.
- **content-strategy** — the content plan this brief is part of.
- **on-page-optimization** — title tag and meta description guidance in section 8–9.
- **featured-snippet-optimization** — section 7 of the brief in depth.
- **eeat-optimization** — E-E-A-T requirements in section 5 in depth.
