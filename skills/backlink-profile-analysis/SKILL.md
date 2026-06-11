---
name: backlink-profile-analysis
description: >-
  Audit the backlink profile — referring domain analysis, link quality assessment,
  toxic link identification, disavow file management, anchor text distribution health
  check, backlink gap analysis vs. competitors, and link profile benchmarking. Works
  for any site. Use when the request is to audit backlinks, analyze the link profile,
  identify toxic links, build or update a disavow file, check anchor text distribution,
  compare backlinks vs. competitors, evaluate domain authority, or investigate a
  manual action or penguin penalty. Trigger on: "backlink audit", "link profile",
  "toxic links", "disavow", "anchor text distribution", "link quality", "referring
  domains", "check backlinks", "domain authority audit", or "backlink gap analysis".
  Pairs with `link-building-strategy`, `link-outreach`, and `algorithm-update-response`.
metadata:
  version: 0.1.0
---

# Backlink Profile Analysis

This skill audits the **full backlink profile** — evaluating link quality, identifying
risks, maintaining anchor text health, and benchmarking authority against competitors.
A healthy backlink profile accelerates ranking growth; a toxic or over-optimized profile
creates risk of manual or algorithmic penalties. This skill informs both the link
building strategy and the disavow file.

## When to use this skill

- Starting a new link building campaign and need a baseline before building more links.
- The site received a manual action related to unnatural links.
- Rankings dropped following a Google core or spam update.
- A site was acquired or merged and the inherited link profile needs vetting.
- Regular quarterly review of backlink profile health.
- Competitor analysis — understanding their link profile to identify gaps and tactics.

## Before you start

Pull referring-domain and anchor data from at least two sources (their indexes
differ — their indexes differ) and cross-reference with GSC's Links report, which
reflects what Google actually credits. Establish the baseline before recommending any
disavow or outreach.

## Data sources

Pull data from at least two tools (their indexes differ):
- **a backlink tool** — largest active backlink index; best for DR and anchor text
- **a backlink-audit tool** — integrates Google Search Console data; best for toxic scoring
- **Google Search Console** → Links → Top linking sites — actual links Google has credited
- **a Trust/Citation-flow tool** — flow-ratio metrics; useful for spotting low-trust profiles

For a thorough analysis, export all referring domains from two backlink tools, deduplicate,
and analyze the combined list.

## Step 1: Profile overview

Pull top-line metrics and establish the baseline:

| Metric | What it measures | Benchmark |
|---|---|---|
| Domain Rating / DA | Site's overall link authority | Compare vs. top 3 ranking competitors |
| Referring Domains | Unique linking domains (quality source) | Compare vs. competitors |
| Referring Pages | Total backlinks (include duplicates) | Less meaningful than referring domains |
| New vs. Lost domains (30d) | Link velocity and churn | Net positive: gaining more than losing |
| Follow vs. Nofollow % | Proportion of equity-passing links | 70–80% followed is typical for healthy profiles |
| .edu / .gov links | High-trust domain types | Good to have; not required |

**Flag:** If lost domains significantly exceed new domains, the profile is decaying. If
new domains are spiking unnaturally (100+ in a week without a PR campaign), this may
be a negative SEO attack or a link scheme being noticed by Google.

## Step 2: Anchor text distribution analysis

Anchor text is the most commonly over-optimized element in link profiles. An unnatural
anchor text distribution is a primary trigger for Google's link spam systems.

**Healthy anchor text distribution:**

| Anchor type | Example | Healthy % |
|---|---|---|
| Branded | "Acme Corp", "Acme.com" | 40–50% |
| Naked URL | "https://example.com" | 15–25% |
| Generic | "click here", "this article", "read more" | 10–20% |
| Partial match | "best project management tips" | 10–15% |
| Exact match | "project management software" | 0–5% |
| Image (no anchor text) | — | Variable |

**Risk signals:**
- Exact-match keyword anchors above 15–20% of the total profile.
- Multiple exact-match keyword anchors pointing to the same page.
- Anchor text manipulation: "buy X cheap", "X reviews", "best X" in large percentages.
- Sudden surge in exact-match anchors from new links.

**What to do with over-optimized anchors:**
Identify the links contributing to the over-optimized anchor types. For toxic or
clearly manipulated links, add to disavow. For natural links with convenient exact-match
text, leave alone — Google can identify the difference between editorial and manipulated.

## Step 3: Link quality assessment

Evaluate referring domains by quality. Flag links as:

**Tier 1 (High value — keep and seek more):**
- DR 50+ domains in the same niche
- Major news outlets and industry publications
- Government (.gov) and education (.edu) sites
- Professional associations in the niche
- High-traffic, active sites with real editorial content

**Tier 2 (Acceptable — monitor):**
- DR 20–50 industry-relevant sites
- Niche blogs and media with real traffic
- Chamber of commerce and local directories
- Supplier, partner, and customer sites

**Tier 3 (Neutral or low-value — note but do not disavow without evidence):**
- Low-DR, low-traffic but real sites
- General directories (DMOZ-style)
- Unrelated but non-spammy sites

**Tier 4 (Toxic — candidate for disavow):**
- Known link farms and PBN networks
- Sites with zero organic traffic and hundreds of outbound links
- Hacked sites (sites that would not naturally link to you)
- Scrapers republishing content with links
- Sites with irrelevant or offensive content
- Links purchased through link-buying networks (evidence: unnatural link pattern)
- Sites with a high a tool's toxic score (e.g. above ~70)

## Step 4: Disavow file management

Only disavow links you have strong evidence are toxic and manipulative. Google's John
Mueller has stated that disavowing links that are not harmful is worse than doing nothing.
Do not disavow low-DR links just because they are low-DR.

**Disavow criteria (any one of the following justifies disavowal):**
1. Part of an identified link scheme (paid links, private blog network).
2. Zero organic traffic AND hundreds of outbound links to unrelated sites.
3. Hacked site (contact page says otherwise, but backlink history shows sudden spike).
4. a tool's toxic score 70+ AND topical irrelevance AND unnatural anchor.
5. Link was purchased or exchanged (agency history reveals this).

**Disavow file format:**

```
# Disavow file for example.com
# Last updated: 2026-06-09
# Contact: seo@example.com

# Spam network: identified link farm cluster
domain:spamnetwork1.com
domain:spamnetwork2.net

# Individual toxic pages (use page-level only when domain has mixed content)
https://example-hacked-site.com/injected-link-page/
```

Use `domain:` to disavow all links from a domain. Use page-level disavowal only when
most of the domain's links are fine but a specific page is toxic.

**Process:**
1. Export all Tier 4 domains.
2. Manually spot-check a sample before adding to disavow (automated tools over-flag).
3. Cross-reference with GSC links to confirm Google has credited the link.
4. Update the disavow file in Google Search Console (Search Console → Settings →
   Disavow links). This is a text file upload.
5. Document every domain added with a reason.

**Frequency:** Review the disavow file quarterly. Negative SEO attacks (a competitor
building spammy links to your site) are rare but real. Monitor for sudden link spikes
via a backlink tool's alerts.

## Step 5: Backlink gap analysis

Compare the target site's backlink profile against the top 3–5 organic competitors.

**What to extract:**
- Referring domains that link to competitors but NOT to your site (link gaps)
- Average DR of competitors' referring domain portfolios
- Anchor text distribution for competitors (are they also over-optimized?)
- Top-linked pages per competitor (what content earns the most links?)

**Tools:**
- a link-intersect report
- a backlink-gap tool

**From the gap analysis, identify:**
1. **Easy wins:** Sites linking to 3+ competitors that haven't linked to you — high
   acceptance likelihood because they already link in the niche.
2. **Domain type gaps:** If competitors have strong .edu or .gov links, that's an
   authority gap; if they have strong media links, digital PR is the solution.
3. **Content gaps:** The competitor's top-linked pages reveal which content types attract
   links in this niche.

## Step 6: Lost link investigation

Review links lost in the past 30–60 days in a backlink tool's lost-links report:
- Were they high-value DR 40+ links? Investigate why the page disappeared.
- Were they links from a redesign or 301 redirect gone wrong?
- If valuable links were lost due to a page change, 301 redirect the old URL to the new
  one to recapture equity.

## Output format

1. **Profile overview dashboard** — key metrics vs. last quarter and vs. top 3
   competitors: DR, referring domains, follow/nofollow ratio, link velocity.
2. **Anchor text distribution chart** — current % by type vs. healthy benchmark; flag
   any over-optimized categories.
3. **Top linking domains list** — the 20 highest-value referring domains; note any at
   risk (low traffic, dormant site).
4. **Toxic link report** — domains recommended for disavow with evidence per domain.
5. **Disavow file update** — complete, properly formatted disavow file ready for upload.
6. **Backlink gap analysis** — domains linking to competitors but not the site, prioritized
   by opportunity.
7. **Link acquisition recommendations** — top 3 link types to pursue based on the gap
   analysis.

See [references/toxic-link-criteria.md](references/toxic-link-criteria.md) for evidence-based toxic-link criteria and a disavow guide (and when to do nothing).

## Common pitfalls

- **Disavowing aggressively.** Disavowing healthy links is more common — and more harmful — than the toxic links it targets; Google already ignores most spam.
- **Over-reacting to anchor distribution** without topical context, flagging exact-match anchors that are actually natural.
- **Trusting a tool's automated "toxic score" as a verdict** instead of manually verifying flagged domains.
- **Treating one provider's index as complete** — link indexes are partial and disagree.
- **Missing recoverable lost links** — a high-DR link dropped by a redesign is often restored with a single 301.

> Only disavow links with clear evidence of manipulation; when in doubt, do nothing — a needless disavow removes real equity.

## Related Skills

- **link-building-strategy** — strategy informed by this audit.
- **link-outreach** — outreach to fill the gaps identified in this analysis.
- **digital-pr-seo** — high-DR links to close the authority gap with competitors.
- **algorithm-update-response** — link profile health as a factor in update recovery.
- **seo-competitive-analysis** — backlink gap as part of full competitive analysis.
