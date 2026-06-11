---
name: redirects-and-status-codes
description: >-
  Use HTTP status codes and redirects correctly for SEO — 301 vs 302 vs 307 vs 308, 404
  vs 410, soft 404s, redirect chains and loops, redirect mapping, and when each code
  preserves or sheds ranking equity. Works for any site and any server or CMS. Use when
  the request is to set up redirects, choose 301 vs 302, fix redirect chains or loops, fix
  soft 404s, handle deleted pages, decide 404 vs 410 vs redirect, or audit status codes.
  Trigger on: "301 vs 302", "redirect chain", "redirect loop", "soft 404", "404 vs 410",
  "set up redirects", "status codes for SEO", "deleted page SEO", "redirect mapping", or
  "fix redirects".
  Pairs with `site-migration`, `indexation-control`, and `technical-seo-audit`.
metadata:
  version: 0.1.0
---

# Redirects & Status Codes

This skill applies the **right HTTP status code to every URL situation** so ranking equity
is preserved when you want it and shed when you don't. Status codes are how the server
tells Google what a URL *is* — moved, gone, temporary, or broken — and the wrong code is a
quiet, common way to leak rankings during redesigns, deletions, and migrations.

## When to use this skill

- Setting up redirects for moved, renamed, or deleted pages.
- Choosing between 301/302/307/308 or between 404/410/redirect for a given case.
- Auditing a site for redirect chains, loops, and soft 404s.
- Building or QA-ing a redirect map (see also site-migration).
- Diagnosing why equity didn't transfer after a move.

## Before you start

For deletions/moves, know two things per URL: does it have **traffic** and does it have
**backlinks**? Those decide whether a URL deserves a specific redirect or can simply 404.
For a crawl of current status codes, use a site crawler; the `redirect_checker.py` tool in
site-migration traces hops for a URL list.

## Redirect codes

| Code | Meaning | SEO effect | Use for |
|---|---|---|---|
| **301** Moved Permanently | Permanent move | Passes equity; Google swaps the indexed URL to the target | Almost all SEO redirects — renames, migrations, consolidations |
| **308** Permanent Redirect | Like 301 but preserves the HTTP method | Same as 301 for SEO | Permanent moves where POST must be preserved (rare in SEO) |
| **302** Found | Temporary move | Keeps the **original** URL indexed; equity stays with the source | Genuinely temporary moves (A/B test, short promo) |
| **307** Temporary Redirect | Like 302 but preserves method | Temporary; original stays indexed | Temporary, method-preserving cases |

**The rule:** for anything permanent, use **301**. A 302 left on a permanent move keeps the
old URL in the index and slows or blocks equity transfer — one of the most common SEO leaks.

## Removal codes

| Code | Meaning | When to use |
|---|---|---|
| **404** Not Found | Page doesn't exist | Default for deleted pages with no traffic, no links, and no equivalent |
| **410** Gone | Permanently removed, intentionally | Same as 404 but a stronger "don't come back" — speeds deindexing of deliberately killed pages |
| **200 + content** | Page exists | The correct response for real pages (see soft-404 trap below) |

**404 vs 410:** functionally similar for SEO; 410 is dropped from the index slightly faster.
Use 410 for content you've deliberately and permanently removed; 404 is fine for everything
else. **Do not redirect a deleted page to the homepage** just to avoid a 404 — see below.

## Soft 404s (a silent ranking drain)
A **soft 404** is a page that returns `200 OK` but has no real content ("No results found",
empty category, "product unavailable"). Google treats these as errors but they waste crawl
and clutter the index. Fixes:
- Return a real **404/410** if the page genuinely has nothing.
- Add real content if it should exist.
- **301** to the closest relevant page if there's a good match.
Never leave an empty page returning 200.

## Deleted pages — decide the response
- **Has a close equivalent** (replaced product, merged article) → **301** to it.
- **Has backlinks or traffic but no equivalent** → 301 to the most relevant parent
  (category/section), not the homepage — homepage catch-alls are treated as soft 404s and
  shed the equity anyway.
- **No traffic, no links, no equivalent** → **404/410**. Not every dead URL needs a redirect;
  mass-redirecting irrelevant URLs to `/` is worse than letting them 404.

## Redirect chains and loops
- **Chain** (A→B→C): each hop dilutes signals and wastes crawl. Collapse to **A→C** directly,
  and update internal links to point at the final URL.
- **Loop** (A→B→A): the page becomes unreachable — must be fixed immediately.
- After any migration or rename, re-crawl to catch chains that form when an old redirect
  now points at a newly-redirected URL.

## Internal links vs redirects
Redirects are a safety net for *external* links and old bookmarks. **Internal** links should
always point at the final, canonical URL — never at a redirect. Linking internally through a
301 wastes crawl and slightly dilutes equity on every hop.

## Output format
1. **Status-code decision per URL** — for the set in scope: keep / 301 / 302 / 404 / 410, with rationale.
2. **Redirect map** — current URL → destination → code, prioritized by traffic and links (see site-migration template).
3. **Chain & loop report** — every multi-hop chain and any loop, with the one-hop fix.
4. **Soft-404 list** — 200-status pages with no real content and the fix per page.
5. **Internal-link fixes** — internal links pointing at redirects to repoint at the final URL.

## Common pitfalls
- **302 on a permanent move** — keeps the old URL indexed and blocks equity transfer.
- **Homepage catch-all redirects** for pages with links/traffic — treated as soft 404s; equity is lost anyway.
- **Redirect chains** left to accumulate after successive renames.
- **Soft 404s** (empty pages returning 200) quietly wasting crawl and cluttering the index.
- **Internal links pointing through redirects** instead of at the final URL.

> Verify the actual returned status code (curl / DevTools / a crawler) — CMS and plugin
> defaults often disagree with what you intended. Tag unverified codes `(assumption)`.

## Related Skills
- **site-migration** — the full migration lifecycle that redirect maps live inside.
- **indexation-control** — pairing status codes with index directives for clean removal.
- **technical-seo-audit** — redirect and status-code checks within the broader audit.
- **internal-linking** — repointing internal links off redirects onto final URLs.
