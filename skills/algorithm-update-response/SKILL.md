---
name: algorithm-update-response
description: >-
  Diagnose and recover from Google algorithm updates — core update impact analysis,
  helpful content update recovery, spam update diagnosis, Penguin/Panda-era link or
  content penalties, update timeline correlation, traffic pattern analysis, recovery
  plan development, and ongoing monitoring during recovery. Use when the request is to
  diagnose a traffic drop after a Google update, recover from a core update, understand
  which update caused the decline, respond to a helpful content update, build a recovery
  plan after algorithm impact, or analyze post-update traffic patterns. Trigger on:
  "algorithm update", "core update", "Google update recovery", "traffic drop after
  update", "helpful content update", "spam update", "Google penalty recovery",
  "ranking drop analysis", "recover from Google update", or "diagnose update impact".
  Pairs with `eeat-optimization`, `content-audit-refresh`, and `backlink-profile-analysis`.
metadata:
  version: 0.1.0
---

# Algorithm Update Response

This skill diagnoses the impact of **Google algorithm updates** and builds recovery
plans. Google runs thousands of algorithmic changes per year, including major named
updates (core updates, helpful content updates, spam updates) that can significantly
shift rankings. Understanding which update caused a drop — and what the update targeted
— determines the right recovery strategy.


See [references/google-update-history.md](references/google-update-history.md) for the major Google update families and how recovery differs for each.

## When to use this skill

- Organic traffic dropped significantly (10%+ or more) within a short window.
- Rankings dropped for a broad set of keywords (not just one or two pages).
- The traffic drop correlates with a known Google algorithm update date.
- The site received a manual action notification in GSC.
- Recovery from a past update is not materializing and a revised plan is needed.
- A competitor who was penalized in an update is now recovering and you want to understand why.

## Before you start

Pin down the exact date the decline began in GA4/GSC before blaming an update — a
gradual slide is usually content decay or a technical issue, not an algorithm change.
Then line the date up against confirmed update timelines (a SERP-volatility tracker).

## Step 1: Correlate the drop to an update

**Establish the timeline:**
1. In GA4: identify the exact date when organic traffic started declining (not just
   the first day it was noticed — the actual inflection point).
2. Compare to the list of recent Google algorithm updates:
   - a SERP-volatility tracker — for confirmed update dates and daily SERP flux
   - Google's own announcements on the Google Search Central blog

**Correlation check:**
- If the traffic drop began within ±3 days of a confirmed Google update: high
  probability the update caused the drop.
- If the traffic drop preceded any known update: likely an internal change, a
  competitor change, or a different factor.
- If the drop was gradual over weeks rather than a sharp inflection: not an algorithmic
  update (updates cause sharp changes); more likely content decay or a technical issue.

## Step 2: Identify the update type

Different update types target different site qualities. The recovery strategy is different
for each.

### Core updates

**What they target:** Overall content quality signals — E-E-A-T, relevance, information
gain, user satisfaction. Core updates are not targeted at spam or links; they are
quality reassessments of how well sites serve user needs.

**Signals of core update impact:**
- Broad traffic declines across many pages (not just one template)
- Competitors with better content quality gained what the site lost
- GSC Performance shows impressions declining across many different queries
- No specific technical issue or link anomaly around the same time

**Recovery:**
Core update recovery requires genuine content quality improvement. Google has stated
that there is no technical fix for a core update impact — only improving the content
quality the update identified as insufficient.

See [../../references/eeat-rubric.md](../../references/eeat-rubric.md) for the full
quality diagnostic rubric.

### Helpful Content updates (HCU)

**What they target:** "People-first" vs. "search-engine-first" content. Sites where the
primary content purpose is ranking rather than genuinely helping users.

**Signals of HCU impact:**
- Content-heavy sites (especially affiliate, review, and information sites) are most affected
- Broad sitewide depression (not just individual pages)
- GSC shows decline across informational queries
- The site has large volumes of AI-generated, thin, or repetitive content
- High proportion of pages that add no original value beyond what competitors already cover

**Recovery:**
HCU recovery is among the most challenging. Google's guidance:
1. Remove or noindex the highest-volume thin or low-quality pages.
2. Improve the remaining content substantially — add original expertise, firsthand
   experience, and genuine information gain.
3. The site-level signal improves only after the overall quality proportion improves
   — one good article doesn't recover the site.
4. Recovery has been documented to take 6–12+ months after improvements are made
   and the next core update reprocesses the site.

**Content audit checklist for HCU:**
- What % of pages have less than 500 words of substantive content?
- What % of pages are near-duplicates of each other?
- What % of pages were created primarily to rank, not to genuinely help a user?
- What % of pages have no author attribution or expertise signals?
- What % of pages could be consolidated into better single resources?

### Spam updates

**What they target:** Link spam, scaled content abuse, cloaking, hidden text/links.

**Signals of spam update impact:**
- Often shows as a sudden ranking loss for a specific keyword set
- GSC Manual Actions report shows a manual action notification
- Backlink audit reveals a large volume of low-quality or purchased links
- The site has engaged in link schemes, PBNs, or content generation at scale

**Recovery from spam impact:**
1. **Link-based spam:** Identify and disavow manipulative links (see **backlink-profile-analysis**).
   Submit a reconsideration request if a manual action is present.
2. **Content spam:** Remove or substantially revise content that was created through
   scaled content abuse.
3. **Cloaking:** Correct any content discrepancies between what Googlebot sees and what
   users see.

### Product review updates

**What they target:** Thin, superficial product review content that doesn't reflect
genuine first-hand testing or expertise.

**Recovery:** Add actual first-hand testing, real product images, comparisons from
personal use, specific feature analysis, and genuine pros/cons — not generic
aggregated summaries.

## Step 3: Conduct the impact analysis

**Quantify the impact:**

```
Traffic impact = (Post-update 28-day organic sessions)
              - (Pre-update 28-day organic sessions)
              / Pre-update 28-day organic sessions × 100
```

**Identify affected pages and queries:**
- In GSC Performance, compare date ranges: 28 days before vs. 28 days after the update.
- Sort by "clicks change" to identify the pages with the largest absolute traffic loss.
- Note: Which page templates were most affected? (All blog posts? Just product reviews?
  Just informational content? Just commercial landing pages?)

**Competitive analysis:**
- Who gained what the site lost? Search the site's most affected keywords and note
  which competitors now rank where the site was.
- What is different about the content that now outranks the site? This reveals what
  the update rewarded.

## Step 4: Build the recovery plan

**Prioritization principle:** Address the most impactful pages first. One top page
recovered is worth more than 50 marginal pages improved.

**Recovery plan structure:**

**Tier 1 — Immediate actions (Weeks 1–4):**
- Fix any technical issues that may have compounded the update impact
- Address manual actions (if any) with immediate fixes + reconsideration request
- Identify the 10–20 pages with the highest traffic loss; begin deep content audits

**Tier 2 — Content quality improvements (Months 1–3):**
- Apply E-E-A-T improvements to affected content (see **eeat-optimization**)
- Add firsthand experience signals, unique data, expert attribution
- Remove or noindex the pages with the lowest quality that are unlikely to be worth
  rehabilitating
- Consolidate near-duplicate content

**Tier 3 — Structural improvements (Months 2–6):**
- Address topical authority gaps (see **topical-authority**)
- Improve the overall quality ratio of the site by adding high-quality content
- Build the backlink profile for authority pages (see **link-building-strategy**)

**Tier 4 — Monitor and iterate (Ongoing):**
- Track the recovery in GSC weekly
- Recovery from core updates typically only shows at the next core update (Google runs
  4–6 core updates per year). Improvements between updates are possible but the full
  recovery signal often comes at the update that follows.

## Step 5: Recovery monitoring

**Leading indicators (appear within weeks):**
- GSC impressions recovering for target queries
- Crawl rate increasing for improved pages (visible in log files)
- Individual page rankings improving in rank tracker

**Lagging indicators (appear over months):**
- Organic traffic recovery
- Full core update recovery (at next core update)
- Revenue/leads recovery

**Monitoring cadence:** Weekly GSC review during recovery phase; monthly comparison
to pre-update baseline.

## Output format

1. **Update correlation report** — traffic decline timeline vs. update dates; most
   likely causative update identified with supporting evidence.
2. **Impact analysis** — quantified traffic and revenue loss; affected pages and
   query types.
3. **Competitive gap analysis** — who gained the lost rankings; what their content
   does differently.
4. **Recovery plan** — Tier 1/2/3/4 action plan with owner, effort estimate, and
   expected timeline.
5. **Recovery monitoring dashboard** — GSC and rank tracking setup specific to the
   recovery.
6. **Recovery progress report** — monthly update on recovery metrics vs. baseline.

## Common pitfalls

- **Assuming every drop is an algorithm update.** Many are technical, seasonal, or competitor-driven — confirm the date and cause first.
- **Hunting for a technical "fix" to a core or helpful-content update,** which reward genuine quality, not a config change.
- **Knee-jerk disavowing links after a core update** (which isn't about links), removing real equity.
- **Expecting fast recovery.** Content-quality recoveries typically land at the next core update, months out.
- **Making dozens of scattered changes** so that, even if you recover, you can't tell what worked.

> Be honest about timelines and uncertainty — never promise a guaranteed recovery date, and never recommend manipulative shortcuts to a quality update.

## Related Skills

- **eeat-optimization** — the primary recovery lever for core and HCU impacts.
- **content-audit-refresh** — systematic content quality improvement at scale.
- **backlink-profile-analysis** — link audit for spam update recovery.
- **technical-seo-audit** — technical factors that may compound an update impact.
- **seo-reporting-roi** — reporting traffic recovery to stakeholders.
- **topical-authority** — building content depth as a long-term recovery strategy.
