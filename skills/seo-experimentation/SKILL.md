---
name: seo-experimentation
description: >-
  Design and run SEO experiments — A/B testing methodology for SEO, split testing title
  tags and meta descriptions, content experiments, statistical validity for SEO tests,
  an SEO split-testing platform-style split testing, pre/post analysis for SEO changes, and building a
  test-and-learn culture for SEO. Use when the request is to test SEO changes before
  rolling them out, run a title tag test, run SEO A/B testing, validate an SEO hypothesis,
  measure the impact of a specific SEO change, or build an SEO experimentation framework.
  Trigger on: "SEO A/B testing", "SEO experiments", "test title tags", "SEO split
  testing", "validate SEO changes", "SEO hypothesis testing", "SEO test framework",
  "an SEO split-testing platform method", "measure SEO change impact", or "SEO controlled experiment".
  Pairs with `on-page-optimization`, `schema-markup`, and `enterprise-seo`.
metadata:
  version: 0.1.0
---

# SEO Experimentation

This skill designs and runs **SEO experiments** — controlled tests that measure the
causal impact of specific SEO changes, separating signal from noise in a search
landscape where correlation is the norm. SEO experimentation is the discipline that
moves SEO from "we think this works" to "we proved this works at a 95% confidence level."

## When to use this skill

- Testing an SEO change before rolling it out across many pages.
- Isolating whether a change actually caused a traffic move (vs. an update or seasonality).
- Running title/meta, schema, or content-structure tests at template scale.
- Building a test-and-learn process for an SEO program.

## Before you start

You need a page set large enough to split (ideally 100+ similar pages) and a clean
measurement window with no major migration or known algorithm update mid-test. Define
the hypothesis, the primary metric (usually GSC clicks), and the success threshold before
you start.

## Why SEO experimentation matters

Standard SEO operates in a noisy environment: rankings change due to algorithm updates,
competitor activity, seasonality, and content decay — all simultaneously. Without
experimentation, it is nearly impossible to determine whether a specific change
actually caused a traffic improvement or whether traffic moved independently.

Experimentation is especially important:
- Before rolling out a title tag format change across 10,000 pages
- When evaluating whether schema markup is improving CTR
- When comparing two content approaches at scale
- Before investing heavily in a strategy that has not been validated for this specific site

## Types of SEO experiments

### Type 1: Time-series / pre-post analysis

**What it is:** Measure a metric before and after a change on the same set of pages.
Compare to a control period or control group.

**Best for:** Single-site changes where you can track a clean before/after window.

**Limitations:** Cannot isolate the change's impact from concurrent algorithm changes,
seasonality, or other simultaneous changes.

**How to run:**
1. Define the change clearly (e.g., "Add FAQ schema to all blog posts").
2. Select the implementation date.
3. Define metrics to measure: organic clicks (GSC), impressions, CTR, average position.
4. Measure 8–12 weeks before and 8–12 weeks after.
5. Compare before vs. after, accounting for seasonal trends (compare same period
   in the prior year as a benchmark).

**Statistical note:** Pre-post analysis is descriptive, not causal. It cannot account
for uncontrolled factors. Use it as a directional signal, not proof.

### Type 2: A/B split test (the gold standard)

**What it is:** Randomly split similar pages into two groups — a control group
(unchanged) and a variant group (with the change applied). Measure the difference
in outcomes between groups over the same time period.

**Why it's better than pre-post:** The control group accounts for changes in the
external environment (algorithm changes, seasonality). If both groups change at the
same rate, the experiment is inconclusive. If only the variant changes significantly,
the change is causal.

**Requirements:**
- A sufficient number of similar pages (minimum 50–100 per group; more is better)
- Pages that are similar enough that the groups can be considered equivalent
- A stable period to run the test (avoid major algorithm updates, site migrations)
- A defined primary metric (typically organic clicks from GSC)

**Best suited for:**
- Title tag format changes across a large template (product pages, blog posts)
- Meta description format changes at scale
- Schema markup addition to a template
- Content structure changes at template level
- Internal linking additions at scale

**Platforms for SEO A/B testing:**
- **an SEO split-testing platform** (enterprise) — purpose-built for SEO split testing at scale
- **An SEO split-testing tool** — an accessible mid-market option
- **Manual Google Optimize alternative** (since Google Optimize sunset) — use your
  CMS template system to manually assign pages to control/variant groups

### Type 3: URL-level split test

**What it is:** Test two versions of the same page at different URLs, splitting traffic
at the CDN or server level. Google sees both versions; whichever performs better in
rankings is the winner.

**Limitations:** Google may penalize duplicate content if the pages are too similar.
Not recommended for most SEO tests. Use type 2 (same page, different template variants
across a page set) instead.

### Type 4: GSC natural experiment

**What it is:** After making a change, use GSC data to analyze changes in clicks,
impressions, and CTR for the affected pages vs. a control group of similar pages.

**Best for:** Quick post-change validation when a full A/B test wasn't possible.

## Designing an SEO experiment

### Step 1: Form a hypothesis

A valid SEO hypothesis has three parts:
1. **Change:** What specific change will be made? (Must be defined precisely enough
   to be reproduced.)
2. **Expected outcome:** What is the predicted impact and direction? ("Adding FAQ schema
   to blog posts will increase average CTR by 10–20% by triggering FAQ rich results.")
3. **Rationale:** Why do you believe this? (Reference data, SERP observation, or
   prior results.)

**Example hypothesis:**
> "Changing blog post title tags from '[Keyword]' to '[Keyword]: [Year] Guide' format
> will increase organic CTR by 5–15% for posts ranking in positions 2–10, because the
> year modifier increases perceived freshness and improves SERP differentiation."

### Step 2: Define the test design

- **Test group:** Which pages will receive the change? (Variant group)
- **Control group:** Which similar pages will remain unchanged?
- **Randomization:** Randomly assign pages to groups (not by topic, age, or traffic —
  random assignment controls for selection bias).
- **Primary metric:** What is the single most important metric? (Clicks from GSC is
  the most direct and cleanest metric for most SEO experiments.)
- **Secondary metrics:** CTR, impressions, average position.
- **Duration:** Minimum 4 weeks; ideally 8 weeks (to get through at least two full
  crawl cycles and accumulate sufficient data).
- **Sample size:** Calculate using statistical power formulas. A rough guide:
  - 50 pages per group: detects effects of 20%+ with reasonable confidence
  - 100 pages per group: detects effects of 15%+
  - 200+ pages per group: detects effects of 10%+

### Step 3: Run the test

1. Implement the change on the variant group only. Do not change the control group.
2. Record the exact implementation date.
3. Document the change in a change log.
4. Do not make other significant changes to the variant pages during the test period.
5. Monitor both groups in GSC weekly — if an external event (algorithm update, major
   news event) affects one group differently, note it.

### Step 4: Analyze results

**Primary analysis:**
- Compare clicks (GSC) for variant vs. control over the test period.
- Express as percentage change: (variant clicks - control clicks) / control clicks.
- Apply statistical significance testing (t-test or a simple online A/B testing
  significance calculator).

**Minimum threshold to declare a winner:**
- 90% statistical confidence for a directional conclusion ("probably works")
- 95% statistical confidence to justify a full-site rollout
- P-value < 0.05 is the standard threshold

**Interpreting inconclusive results:**
If the result is not statistically significant, it means:
- The effect is too small to detect at this sample size, OR
- The change has no effect
Extend the test duration or increase the sample size, then re-evaluate.

### Step 5: Implement or reject

**If variant wins (statistically significant positive result):**
Roll out the change to all eligible pages. Document the test and its result in the
SEO knowledge base.

**If test is neutral or negative:**
Do not implement. A null or negative result is valuable data. Document why the
hypothesis was wrong.

## SEO experimentation calendar

Build a quarterly experimentation roadmap. Run tests sequentially, not concurrently,
on the same page set (concurrent tests contaminate each other's results).

**Prioritization framework for tests:**
1. Impact potential (how many pages affected × expected effect size)
2. Cost of implementation (low-effort changes first — title tags, meta descriptions)
3. Reversibility (title tag changes are reversible; structural changes are harder)
4. Strategic value (tests that answer strategic questions > pure optimization)

**Target:** 1–2 completed SEO experiments per quarter for a focused site; 4–6 for
a large site with sufficient page volume for testing.

## Output format

1. **Experiment brief** — hypothesis, change definition, test design, success criteria.
2. **Group assignment** — control and variant page lists.
3. **Test results report** — metrics by group, statistical significance calculation,
   conclusion.
4. **Rollout recommendation** — implement / reject / extend, with rationale.
5. **Experimentation log** — record of all past experiments, their results, and
   implementation status.

## Common pitfalls

- **Pre/post analysis with no control group,** so an algorithm update or seasonality gets credited to your change.
- **Calling a winner before statistical significance** — SEO data is noisy and needs enough pages and time.
- **Overlapping tests on the same pages,** contaminating every result.
- **Testing on too few pages** to detect a realistic effect size.
- **Changing other things on the test pages mid-experiment,** breaking the comparison.

> Report results honestly, including null and negative outcomes — a clean "it didn't work" is valuable data, and cherry-picking wins corrupts the program.

## Related Skills

- **on-page-optimization** — title tag and meta description tests.
- **schema-markup** — schema addition tests (FAQ schema, Article schema).
- **content-strategy** — content format experiments.
- **seo-reporting-roi** — experiment ROI projections.
- **enterprise-seo** — experimentation at enterprise scale with an SEO split-testing platform.
- **algorithm-update-response** — distinguishing algorithm change impact from test results.
