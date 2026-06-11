---
name: eeat-optimization
description: >-
  Build and strengthen E-E-A-T signals — Experience, Expertise, Authoritativeness, and
  Trustworthiness — across a site and its content. Covers author credentials, author
  schema, about page and trust signals, first-person experience indicators, third-party
  corroboration, YMYL compliance, and E-E-A-T audit scoring. Works for any business and
  any content type. Use when the request is to improve E-E-A-T, build trust signals,
  add author credentials, strengthen content authority, recover from a helpful content
  or core update loss, improve on YMYL topics, or audit and score E-E-A-T. Trigger on:
  "E-E-A-T", "EEAT", "trust signals", "author credentials", "expertise signals",
  "helpful content", "content authority", "YMYL", "Google quality rater signals",
  or "improve content trustworthiness".
  Pairs with `link-building-strategy`, `digital-pr-seo`, and `schema-markup`.
metadata:
  version: 0.1.0
---

# E-E-A-T Optimization

This skill builds and strengthens **Experience, Expertise, Authoritativeness, and
Trustworthiness (E-E-A-T)** signals — the quality dimensions Google's systems and human
Quality Raters use to evaluate content. E-E-A-T is not a direct ranking signal but
shapes algorithm training and quality system evaluations. Weak E-E-A-T is a consistent
contributor to core update losses; strong E-E-A-T is a moat that is difficult for
low-quality sites to replicate.

See [../../references/eeat-rubric.md](../../references/eeat-rubric.md) for the full
scoring rubric.

## When to use this skill

- The site lost rankings during a Google core update or helpful content update.
- Content is technically sound but not ranking despite good on-page optimization.
- The site covers YMYL topics (health, finance, legal, safety) and needs to meet
  the higher E-E-A-T bar for those categories.
- The site has anonymous or poorly-credentialed authorship.
- An E-E-A-T audit scores the site below "Adequate" (7/12).
- The site is new and needs to establish authority signals from the start.
- A specific article is competing with authors who have demonstrably stronger credentials.

## Before you start

Read `seo-foundation.md` for YMYL classification and brand constraints. Run the
[../../references/eeat-rubric.md](../../references/eeat-rubric.md) scoring framework
against the site to establish a baseline score before recommending changes.

## Dimension 1: Experience

**What Google looks for:** Evidence that the author has direct, firsthand experience
with the topic — not just research. This was added with the second "E" in E-E-A-T,
specifically to address AI-generated and research-aggregated content.

**How to signal experience:**

1. **First-person case data** — specific results, outcomes, and numbers from personal
   or organizational experience. "We tested this with 50 clients" is stronger than
   "studies show."
2. **Original photography and screenshots** — unique visuals that could only come from
   someone who actually did the thing. Stock images do not signal experience.
3. **Specific anecdotes** — dated, contextual stories about real use or application.
4. **Failures and nuance** — an expert who experienced a topic knows what went wrong.
   Content that acknowledges complexity signals genuine experience.
5. **Quantified timelines** — "After 6 months of testing" carries more experience weight
   than "in our experience."

**For YMYL topics:** Experience alone is insufficient for medical, financial, or legal
advice. Pair experience signals with formal credentials.

## Dimension 2: Expertise

**What Google looks for:** Demonstrable knowledge of the subject matter — either formal
credentials or recognized deep practical expertise.

**How to signal expertise:**

1. **Author bio with credentials** — every article should have a byline. Author bio
   pages (or inline bios) should state:
   - Relevant professional credentials (certifications, degrees, licenses, titles)
   - Years of experience in the field
   - Previous publications or media appearances
   - External profiles (LinkedIn, professional associations)
   These should be true and verifiable.

2. **Author schema (Person)** — implement Person schema on author bio pages and in
   Article schema. Include `jobTitle`, `worksFor`, `sameAs` (LinkedIn, professional
   org profiles). This makes credentials machine-readable.

3. **Cited original sources** — linking to primary research (peer-reviewed papers,
   official statistics, authoritative studies) signals that the author worked from
   first principles, not tertiary summaries.

4. **Depth and precision** — expert writing uses precise domain vocabulary and avoids
   oversimplification on nuanced topics. Review articles for accuracy; inaccuracies
   are a direct E-E-A-T negative.

5. **Expert contributors and quotes** — if the author doesn't have the required
   credentials for a topic, bring in a credentialed expert as a reviewer or contributor.
   Clearly attribute their expertise.

## Dimension 3: Authoritativeness

**What Google looks for:** Recognition from others in the field that the site or author
is a credible source.

**How to signal authoritativeness:**

1. **Backlinks from topically relevant, authoritative domains** — the most powerful
   authoritativeness signal. A backlink from a respected industry site vouches for the
   domain. This is why **link-building-strategy** and **digital-pr-seo** are the primary
   drivers of this dimension over time.

2. **Brand mentions in press and media** — being referenced in industry publications,
   news articles, or by recognized experts signals that others consider you an authority.
   Even unlinked mentions contribute.

3. **Third-party reviews and ratings** — on Google Business Profile, Trustpilot, G2,
   Capterra, or industry-specific platforms. Volume, recency, and sentiment all count.

4. **Thought leadership content** — original research, data studies, and proprietary
   methodologies that others cite. Creating content that becomes a reference for the
   industry is the highest authority signal.

5. **Speaking and awards** — industry conference appearances, awards from recognized
   bodies, and editorial coverage in trade publications.

## Dimension 4: Trustworthiness

**The most important E-E-A-T dimension.** A score of 0 or 1 on Trust caps the overall
E-E-A-T assessment at "Needs Work" regardless of other scores.

**Technical trust signals:**
- HTTPS on all pages (required baseline)
- No mixed-content warnings
- Valid SSL certificate (not expired)
- Fast, stable site (no frequent downtime)

**Transparency signals:**
- **About page** — clear explanation of who runs the site, their mission, and
  their qualifications. For brands: company history, team, location.
- **Contact page** — a real, monitored contact method (not just a form).
- **Privacy policy** — required for any site collecting user data.
- **Editorial standards** — for content-heavy sites, a brief editorial policy stating
  how content is created, reviewed, and updated.
- **Corrections policy** — how the site handles factual errors.
- **Disclosures** — affiliate disclosures, sponsored content disclosures, conflict of
  interest disclosures (especially important for YMYL).
- **Date transparency** — accurate `datePublished` and `dateModified` on all articles.
  Do not use current date on old content to fake freshness.

**Content accuracy:**
- Every factual claim should be accurate and verifiable.
- Statistics should link to primary sources (government data, peer-reviewed research,
  industry studies).
- YMYL claims (medical, financial, legal) must reference licensed professionals.
- Do not publish unverified or speculative information as fact.

## YMYL-specific requirements

For health, finance, legal, safety, and civic content:
- Authors require formal credentials (licensed professional, academic expert).
- All medical/financial/legal advice must be reviewed by a licensed expert with their
  credentials prominently stated.
- Content must include appropriate disclaimers ("consult a qualified professional").
- Sources must be primary (clinical studies, official guidelines, regulatory publications).
- Anonymous or AI-generated YMYL content without editorial expert review is high-risk.

## E-E-A-T audit output

1. **Rubric score** — score per dimension (0–3) and total (/12); maturity stage.
2. **Top 3 E-E-A-T gaps** — the specific, fixable signals missing by dimension.
3. **Prioritized improvement plan** — ordered by: Trust fixes first, then Expertise,
   Experience, Authoritativeness. Each action with estimated effort.
4. **Author schema to implement** — Person JSON-LD for key authors.
5. **About / trust page recommendations** — specific content to add or improve.
6. **Content credential gaps** — articles that need author upgrades or expert review.

See [references/ymyl-checklist.md](references/ymyl-checklist.md) for a YMYL compliance checklist for health, finance, legal, and safety content.

## Common pitfalls

- **Treating E-E-A-T as an on-page checklist.** Authoritativeness is earned off-site through citations and reputation — you cannot self-declare it.
- **Faking author bios or credentials.** Fabricated expertise backfires, especially on YMYL topics.
- **Author boxes with no real, verifiable people behind them** — Person schema pointing at nothing helps nothing.
- **Ignoring Trust as the gating dimension.** Shaky accuracy or no transparency caps the whole assessment regardless of expertise.
- **Expecting overnight movement.** E-E-A-T improvements mostly re-weight at the next core update.

> Never invent or inflate credentials, experience, or reviews to manufacture E-E-A-T — fabricated trust signals are both an integrity violation and a core-update liability.

## Related Skills

- **link-building-strategy** — builds the backlink authority that drives E-E-A-T
  Authoritativeness over time.
- **digital-pr-seo** — earns media coverage and brand mentions (Authoritativeness).
- **schema-markup** — Person and Organization schema for machine-readable credentials.
- **content-audit-refresh** — adding E-E-A-T signals during content refreshes.
- **algorithm-update-response** — E-E-A-T improvements as core update recovery.
