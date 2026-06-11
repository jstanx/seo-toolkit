---
name: seo-content-writing
description: >-
  Write content that ranks and reads well — turning a brief into a finished page that
  satisfies search intent, earns the click, and demonstrates real expertise. Covers intent
  satisfaction, answer-first structure, depth without padding, natural keyword and entity
  usage, E-E-A-T in the prose, formatting for skimmers and snippets, and avoiding the
  patterns that read as AI filler. Works for any content type. Use when the request is to
  write SEO content, draft an article or guide from a brief, improve the actual writing of
  a page, make content rank-worthy, or write content that doesn't read like filler. Trigger
  on: "write SEO content", "draft this article", "write a blog post that ranks", "make this
  content better", "write for SEO", "content writing", or "turn this brief into a page".
  Pairs with `content-briefs`, `on-page-optimization`, and `eeat-optimization`.
metadata:
  version: 0.1.0
---

# SEO Content Writing

This skill turns a brief into a **finished page that both ranks and is worth reading** —
the execution step between `content-briefs` (the plan) and `on-page-optimization` (the
elements). Ranking content isn't keyword-stuffed copy; it's writing that answers the
searcher's question better and more credibly than what already ranks. If a human wouldn't
choose to keep reading it, Google won't keep ranking it.

## When to use this skill

- Drafting a new article, guide, or landing page from a brief.
- Rewriting a thin or underperforming page into something rank-worthy.
- Improving the actual prose of content that's optimized on paper but flat to read.
- Producing content that needs to demonstrate genuine expertise (E-E-A-T) in the writing.

## Before you start

Work from a brief (see `content-briefs`): the target keyword, the dominant intent and SERP
format, the differentiation angle, the required topics, and the E-E-A-T requirements. Don't
write before you know **what this page must say that the ranking pages don't** — without
that, you're producing another summary that can't displace them.

## Principle 1: Satisfy the intent, fast

The searcher has one job in mind. Lead with the answer.
- **Answer-first.** For informational queries, give the direct answer in the first 1–2
  paragraphs, then expand. Don't bury it under a 200-word warm-up.
- **Match the format the SERP rewards.** If the top results are step-by-step lists, write
  steps; if they're comparison tables, build the table. The brief's SERP analysis tells you which.
- **Cover the whole question.** Address the obvious follow-up questions (the PAA set) on the
  page so the reader doesn't bounce back to Google.

## Principle 2: Depth without padding

Length should come from **substance**, not filler.
- Every section earns its place by adding information the reader needs.
- Cut throat-clearing ("In today's fast-paced world…"), restated questions, and obvious
  definitions the audience already knows.
- Match the depth of the top results, then exceed it on the angle where you're stronger — not
  by writing more words, but by covering what they skip.

## Principle 3: Information gain (the differentiator)

A page that only restates what's already ranking has no reason to outrank it. Add something
genuinely new:
- Firsthand experience, original testing, specific examples, or real numbers from your own work.
- A clearer framework or a sharper opinion than the generic consensus.
- The nuance, edge cases, and failure modes that thin content skips.
This is what turns "another article on X" into "the article on X."

## Principle 4: Keywords and entities, naturally

- Use the primary keyword where it reads naturally — title, H1, first ~100 words, and a
  heading or two. **No density target**; if a human notices the repetition, it's too much.
- Cover the **entities** the topic implies (the people, products, tools, standards, and
  related concepts a knowledgeable writer would mention). Comprehensive entity coverage
  signals expertise far more than keyword frequency.
- Use the audience's own vocabulary (from reviews, forums, support tickets), not just jargon.

## Principle 5: Write with demonstrated expertise (E-E-A-T in the prose)

- Show experience: "When we tested this on X…", specific outcomes, original screenshots.
- Be precise: correct terminology, accurate claims, no hand-waving on nuanced points.
- Cite primary, authoritative sources for facts and statistics (link them).
- Acknowledge trade-offs and limitations — certainty about everything reads as inexpert.

## Principle 6: Format for skimmers and snippets

- Short paragraphs (2–4 sentences); one idea each.
- Descriptive H2/H3s phrased the way people ask the question.
- Lists for steps and sets; tables for comparisons (both are snippet candidates).
- Bold the key takeaway in a dense section so a skimmer catches it.
- Put a 40–60 word, self-contained answer directly under the heading you want to win a
  featured snippet for.

## Avoiding "AI filler" tells

Patterns that make content feel generated and forgettable — cut them:
- Hedging everywhere ("it's important to note", "in conclusion", "the world of…").
- Symmetrical, listy paragraphs that all say the same amount of nothing.
- Restating the question as the answer's first sentence.
- Vague universal claims with no specifics, examples, or numbers.
- A summary that adds nothing the body didn't already say.

## Output format
Deliver the **finished, publish-ready content**, plus:
1. The **40–60 word snippet block** for the target query, called out.
2. A short note on the **differentiation angle** the draft delivers (what it says that the
   top results don't).
3. Any `(assumption)` flags where a fact, statistic, or example needs the client to confirm
   or supply real data.

## Common pitfalls
- **Writing before the brief's differentiation angle exists** — produces another undisplaceable summary.
- **Padding to a word count** instead of matching the depth the query needs.
- **Keyword-led prose** that reads for the algorithm, not the human.
- **Generic expertise** — no firsthand detail, examples, or numbers, so it reads as filler.
- **Burying the answer** under a long warm-up the searcher won't wait through.

> Never invent statistics, quotes, sources, or firsthand results to sound authoritative —
> mark places that need real data with `(assumption)` for the client to supply. Fabricated
> expertise is both a trust failure and a core-update liability.

## Related Skills
- **content-briefs** — the plan this skill executes against.
- **on-page-optimization** — the title, meta, heading, and slug elements around the prose.
- **eeat-optimization** — the experience, expertise, and trust signals to build into the writing.
- **featured-snippet-optimization** — structuring the snippet block to win position zero.
- **content-strategy** — where this piece sits in the cluster and what it links to.
