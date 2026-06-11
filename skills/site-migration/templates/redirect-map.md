# Redirect Map

> The migration source of truth. Every current URL with organic traffic OR external links
> must have a row here, mapped to a specific destination. Verify with `redirect_checker.py`
> after launch.

## Map
| Current URL | New URL | Type | Traffic (12mo)* | Ext. links* | Priority | Verified (301, 1 hop) |
|---|---|---|---|---|---|---|
| /old-page | /new-page | 301 | 1,200 | 4 | High | ☐ |
| | | 301 | | | | ☐ |

\* From analytics/GSC + a link tool. Sort by traffic + links descending.

## Rules
- **301** for all permanent moves.
- **Map to the closest content match**, not the homepage. A discontinued product → its
  category, not `/`.
- **No catch-all-to-homepage** for URLs that have traffic or links.
- **One hop**: if A→B today and B is moving to C, write A→C directly (no chains).
- Every URL with **external links** gets a specific destination (preserve the equity).

## Pre-launch checks (per row, on staging)
- ☐ Returns **301** (not 302/307).
- ☐ Lands on the destination in **one hop**.
- ☐ Destination is **200** and has the equivalent content (parity).

## Coverage check
- ☐ Every URL from the full crawl is in this map (or intentionally 410'd).
- ☐ Every URL with external links is in this map.
- ☐ Every top-traffic landing page (12mo) is in this map.
