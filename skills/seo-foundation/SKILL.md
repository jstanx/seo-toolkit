---
name: seo-foundation
description: >-
  Build and maintain the single source-of-truth context file for SEO work —
  business goals, target audience, primary and secondary keyword sets, competitor
  landscape, current organic baseline, technical environment, and brand constraints.
  Every other SEO skill reads this file first. Works for any business type, B2B or B2C,
  product or service, local or national. Use at the start of any SEO engagement, when
  onboarding a new site or client, or whenever another SEO skill needs context that
  does not exist yet. Trigger on: "set up our SEO context", "start SEO for this site",
  "SEO onboarding", "what keywords should we target", "build our SEO foundation",
  or "the agent needs context about our business".
  Pairs with `keyword-research` and `seo-competitive-analysis`.
metadata:
  version: 0.1.0
---

# SEO Foundation

This skill builds `seo-foundation.md`, the **source-of-truth file every other SEO skill
reads first**. You can't earn rankings without context — what the business sells, who is
searching, the keywords that matter, who already ranks, and where the site stands today.
Captured once, it makes every downstream audit, content brief, and authority play
sharper. Output is one Markdown file at the root of the workspace; other skills look for
it by name and point here if it's missing.

## When to use this skill

- Starting SEO work on a new brand, site, or client.
- Another SEO skill needs business context, keyword targets, competitors, or a baseline
  and none exists.
- The context is stale — the business has pivoted, a new competitor has appeared, a new
  product line was launched, or rankings have materially changed.
- A new team member or AI agent needs to get up to speed fast.

## Before you start

Nothing else is required — this is usually the first SEO skill run. Gather whatever
already exists: access to the website, Google Search Console and Analytics (if set up),
any prior SEO work or audits, and someone who can answer business questions (goals,
margins, ideal customer). Missing data is fine — capture what exists and tag the rest
`(assumption)` to confirm later.

## How to build it

Work like a strategist in a discovery call, not a data-entry form: pull everything you
can from what the user already has, then ask only for what's genuinely missing, a few
questions at a time. **Completeness is optional** — capture what you can, tag gaps with
`(assumption)`, and ship a useful file anyway; a thin foundation today beats a perfect
one never. A good first move is a quick **organic baseline** (current rankings, organic
traffic, top landing pages from GSC) — that snapshot grounds every decision that follows.

## Integrating existing context

Many businesses already have a positioning doc, ICP profile, brand guide, or prior SEO
report. Reuse it — don't start from scratch, don't blindly copy it.

- **Reference, don't duplicate.** One source of truth per fact; the foundation is a thin
  optimization layer on top of existing business context, not a replacement.
- **Carry over** offering, personas, positioning, differentiators, voice, and any keyword
  or competitor data. **Add the SEO-specific layers** a brand doc lacks: search-intent
  mapping, keyword prioritization by volume and difficulty, organic baseline, and
  technical environment.
- **Sharpen, don't transplant.** SEO needs specifics: keywords with real volume data, the
  URLs actually ranking (not topics the business *thinks* it ranks for), and competitors
  as Google defines them (whoever outranks you), not just commercial rivals.

## Gather areas

Cover as many as the user can provide. Each is optional.

1. **Business overview** — industry, business model (B2B/B2C, SaaS/service/ecommerce),
   primary revenue streams, geographic focus, and stage of growth.

2. **Goals & success metrics** — what organic search needs to deliver (leads, sales,
   traffic, brand visibility), KPI targets, and timeframe.

3. **Target audience & personas** — who is searching for this category, what problems
   they are solving, what language they use, and what stage of the buyer journey matters
   most.

4. **Primary keyword set** — the core commercial and informational keywords the site
   must rank for. Prioritize by: search volume, keyword difficulty, business value, and
   current position. Aim for a focused set of 20–50 priority keywords, not an exhaustive
   list of thousands.

5. **Search intent map** — for each priority keyword, classify the dominant intent:
   informational (learn), navigational (find a site), commercial investigation (compare
   options), or transactional (buy/act). Intent mismatch is the most common reason
   well-optimized pages don't rank.

6. **Competitor landscape** — who is outranking the site for its core keywords. This
   is the SEO competitor set (who Google ranks above you), not just business competitors.
   Note domain authority, content depth, and backlink profile relative to the site.

7. **Organic baseline** — current state: organic traffic volume, top organic landing
   pages, average rankings for priority keywords, indexed page count, Domain Rating/
   Authority, backlink count. Pull from GSC, GA4, and a link tool.

8. **Technical environment** — CMS, hosting platform, site rendering (server-side vs.
   client-side), CDN, current Core Web Vitals pass/fail status, whether the site is on
   HTTPS, approximate page count, and any known technical issues.

9. **Content inventory** — approximate count and status: what content exists, what
   performs, what is thin or outdated, and what gaps are obvious.

10. **Brand & constraints** — tone of voice, restricted terms, regulated topics (YMYL:
    health, finance, legal), editorial standards, and any historical SEO issues (manual
    actions, algorithm hit, negative SEO).

## Output template

Produce the file using the structure in
[templates/seo-foundation-template.md](templates/seo-foundation-template.md). Omit a
section only if it truly does not apply; prefer a short `(assumption)`-tagged draft over
blank. Keep it tight enough to read in a few minutes.

## Maintenance

Treat this file as living. When other SEO work surfaces something — a keyword cluster
that converts, a competitor that keeps winning featured snippets, a new ranking
opportunity, a technical issue that's been hiding — update the foundation file and bump
the date. The whole library compounds off this file staying current.

## Common pitfalls

- **Treating it as a one-time form.** The foundation decays — revisit it when the business pivots, a new competitor appears, a product line launches, or rankings move materially.
- **Listing aspirational keywords** the business *wishes* it ranked for instead of the language real customers use. Ground the keyword set in customer vocabulary and intent.
- **Vague goals like "more traffic."** Without a revenue or lead target tied to specific pages, every later prioritization decision becomes a guess.
- **Copying a competitor set from a sales deck.** Real SEO competitors are whoever ranks for your target keywords — often not your business competitors.
- **Recording a baseline with no dates or sources,** so months later you cannot prove whether anything actually improved.

> Mark anything you could not verify as `(assumption)` and confirm it before betting strategy on it — never invent traffic, revenue, or ranking numbers.

## Related Skills

- **keyword-research** — expands, validates, and prioritizes the target keyword set.
- **seo-competitive-analysis** — deepens the competitor picture.
- **technical-seo-audit** — turns the technical environment into a scored audit.
- **serp-analysis** — analyzes the SERP landscape for priority keyword sets.
- All content, authority, local, ecommerce, and measurement skills read this file for
  business context, audience, keyword targets, and baseline.
