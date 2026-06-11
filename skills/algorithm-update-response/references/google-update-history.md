# Google Algorithm Update Reference

A companion to `algorithm-update-response`: the major update families, what each targets, and
how recovery differs. Use it to translate "traffic dropped around [date]" into "this is what
that update rewards, so this is the fix."

> Exact rollout dates change every year. Confirm the specific date and update name against a
> live tracker before drawing conclusions:
> - **Google Search Status Dashboard** (status.search.google.com) — official ranking-update log
> - **a SERP-volatility tracker** — running commentary and dates
> - **A SERP-volatility tracker** — daily SERP flux
> Treat any correlation as `(assumption)` until the date lines up within ±3 days.

## Update families and what they target

| Family | What it evaluates | Typical victims | Recovery lever |
|---|---|---|---|
| **Core updates** (several/year) | Overall quality, relevance, E-E-A-T, how well the page satisfies intent | Sites whose quality lags the current bar; thin or undifferentiated content | Genuine quality + E-E-A-T improvement; recovery usually lands at a *later* core update |
| **Helpful content system** (now folded into core) | "People-first" vs "search-first" content | Mass-produced, AI-spun, or affiliate-thin sites; unhelpful filler | Remove/improve low-value pages; raise the site-wide quality ratio |
| **Spam updates / SpamBrain** | Link spam, scaled content abuse, cloaking, hidden text | Bought links, PBNs, auto-generated pages, doorway pages | Remove/disavow manipulative links; delete spam; fix cloaking; reconsideration if a manual action |
| **Product reviews / Reviews system** | Depth and first-hand experience in reviews | Thin "best X" affiliate roundups with no real testing | Add genuine hands-on testing, original media, pros/cons, comparisons |
| **Link spam updates** | Unnatural inbound/outbound links | Link schemes, paid links without nofollow/sponsored | Audit and disavow; correct outbound paid links' attributes |
| **Manual actions** (not algorithmic) | A human reviewer flagged a guideline violation | Sites with egregious spam/link issues | Fix the violation, then file a reconsideration request in GSC |

## Diagnosis flow

1. **Pin the exact date** the decline began (GA4/GSC), not when you noticed it.
2. **Match to a confirmed update** within ±3 days. No match → likely *not* an algorithm
   update (suspect technical, seasonal, or competitor causes instead).
3. **Read the pattern:**
   - Broad, site-wide drop across many queries → **core / helpful content** (quality).
   - Sudden drop on a keyword set + manual action notice → **spam / manual** (links or spam).
   - Drop concentrated on review/affiliate pages → **reviews system**.
4. **Confirm with competitors:** who took your rankings, and what do they do better? That
   reveals what the update rewarded.

## Recovery expectations (set these honestly)

- **Technical/spam fixes:** can recover within weeks once re-crawled.
- **Core / helpful-content (quality) recoveries:** typically only materialize at the **next
  core update** — often **3–6+ months** out — and only if the underlying quality genuinely
  improved. There is no config-change shortcut.
- **Manual action:** recovery follows a successful reconsideration request.

## What *not* to conclude

- A core update is **not** about links — don't knee-jerk disavow after one.
- One refreshed article won't lift a site-wide helpful-content suppression; the **proportion**
  of quality content has to change.
- Recovering at the next update is normal; making dozens of scattered changes in between means
  you won't know what worked. Change deliberately and document it.
