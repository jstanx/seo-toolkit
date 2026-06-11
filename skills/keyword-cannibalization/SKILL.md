---
name: keyword-cannibalization
description: >-
  Diagnose and fix keyword cannibalization — when two or more pages on the same site
  compete for the same query, splitting signals and capping rankings. Covers how to detect
  it in Search Console, confirm it's real (not just shared impressions), and fix it by
  consolidating, re-mapping, de-optimizing, or canonicalizing. Works for any site. Use when
  the request is to find or fix cannibalization, stop pages competing with each other,
  decide which of two similar pages should rank, consolidate overlapping content, or
  resolve fluctuating rankings between pages. Trigger on: "keyword cannibalization",
  "pages competing with each other", "which page should rank", "two pages same keyword",
  "consolidate overlapping content", or "rankings flipping between pages".
  Pairs with `keyword-research`, `content-audit-refresh`, and `on-page-optimization`.
metadata:
  version: 0.1.0
---

# Keyword Cannibalization

This skill finds and resolves **keyword cannibalization** — multiple pages on one site
competing for the same query so that Google can't tell which to rank, splitting links,
clicks, and relevance across both. The symptom is usually a keyword that won't break
through, or two URLs that keep swapping positions for the same term.

## When to use this skill

- A target keyword is stuck despite good content, and more than one of your pages ranks for it.
- Two URLs flip-flop in and out of the SERP for the same query.
- A content audit shows overlapping articles on near-identical topics.
- Before publishing new content, to confirm it won't compete with an existing page.
- After scaling content quickly (the usual cause of accidental overlap).

## Before you start

Have GSC access and the keyword set from `keyword-research`. Cannibalization is diagnosed
from real data, not by eyeballing titles — two pages with similar titles may target
genuinely different intents and not compete at all.

## Step 1: Detect it (in Search Console)

1. GSC → Performance → filter to a specific **query**.
2. Switch to the **Pages** tab. If **two or more URLs** receive impressions/clicks for that
   exact query over time, you may have cannibalization.
3. Look at the trend: do the URLs **alternate** in average position over weeks? Alternating
   is the strongest signal — Google keeps switching which page it trusts.

At scale, export Performance (query + page) and flag any query where impressions are split
across multiple URLs.

## Step 2: Confirm it's real (not a false alarm)

Shared impressions are not automatically a problem. It's only cannibalization when the pages
**compete for the same intent**. Confirm:
- Do the pages target the **same dominant intent** (run a quick SERP check)? Two pages can
  share a keyword while serving different intents (a guide vs. a product page) and both be fine.
- Is the keyword **important** (volume / business value)? Don't spend effort on incidental overlap.
- Are both pages actually trying to rank for it, or is one just incidentally mentioning the term?

If the pages serve genuinely different intents, it's **not** cannibalization — leave them.

## Step 3: Choose the fix

Pick based on the relationship between the competing pages:

| Situation | Fix |
|---|---|
| Two thin pages on the same topic/intent | **Consolidate** — merge into one strong page; 301 the weaker URL to it |
| One clearly stronger page + one weak duplicate | **301** the weak page to the strong one |
| Both pages valuable but overlapping on one term | **Re-map & differentiate** — assign the keyword to one page; shift the other to a related secondary keyword and re-optimize its title/H1/intro |
| Many near-duplicate URLs (params, tags) | **Canonical** the duplicates to the preferred URL (see indexation-control) |
| A category and an article both targeting a commercial term | **Decide by intent** — give the commercial term to the page matching the dominant SERP format; de-optimize the other for it |

**De-optimizing** means removing the competing signal from the page that should *not* rank
for the term: take the keyword out of its title tag, H1, and first paragraph, and point an
internal link with that anchor at the page that *should* rank.

## Step 4: Reinforce the winner

After consolidating or re-mapping:
- Point internal links (with the target anchor) to the chosen page.
- Make sure the chosen page is the one in the sitemap; remove/redirect the loser.
- Update any external-facing links you control to the winner.

## Step 5: Monitor

Cannibalization fixes take a few weeks to settle. Watch the query in GSC: a single URL
should consolidate the impressions and the average position should improve and stabilize
(stop alternating).

## Output format
1. **Cannibalization list** — queries where multiple URLs compete, with the URLs and evidence (alternating positions / split impressions).
2. **Confirmed vs. false alarms** — which are genuine same-intent competition and which are different-intent overlap to leave alone.
3. **Fix per case** — consolidate / 301 / re-map / canonical / de-optimize, with the specific URLs.
4. **Internal-link & redirect plan** — links and redirects to point at each chosen winner.
5. **Monitoring note** — the queries to watch and what "resolved" looks like.

## Common pitfalls
- **Calling shared impressions cannibalization** when the pages serve different intents and both should exist.
- **Deleting a page without redirecting it,** dropping any equity it held.
- **Consolidating into the weaker URL** — merge into the page with more links/authority, not the newer one.
- **Forgetting to de-optimize the loser,** so it keeps competing even after you pick a winner.
- **Expecting instant results** — re-ranking after consolidation takes weeks.

> Diagnose from Search Console data, not assumptions; never merge or redirect a page before
> confirming the competition is real and the chosen winner actually has the stronger profile.

## Related Skills
- **keyword-research** — clustering by intent prevents cannibalization before it happens.
- **content-audit-refresh** — consolidation and pruning of overlapping content.
- **on-page-optimization** — de-optimizing the loser and reinforcing the winner.
- **serp-analysis** — confirming whether two pages truly share intent.
- **indexation-control** — canonical handling for near-duplicate URL overlap.
