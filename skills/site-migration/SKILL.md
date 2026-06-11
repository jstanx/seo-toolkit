---
name: site-migration
description: >-
  Plan and execute SEO-safe site migrations — domain moves, URL restructuring, CMS
  changes, HTTPS migrations, and website redesigns. Covers pre-migration audit, redirect
  mapping, post-migration monitoring, and traffic recovery. Works for any migration type
  and any site scale. Use when the request is to migrate a website, change domain names,
  restructure URLs, move to a new CMS, redesign the site architecture, or recover
  rankings after a migration. Trigger on: "site migration", "domain change", "URL
  restructure", "CMS migration", "redesign SEO", "moving to a new domain",
  "redirect mapping", "301 redirects for migration", "traffic dropped after redesign",
  or "migration SEO checklist".
  Pairs with `technical-seo-audit`, `site-architecture`, and `algorithm-update-response`.
metadata:
  version: 0.1.0
---

# Site Migration

This skill manages **SEO-safe site migrations** — the process of moving or restructuring
a website in a way that preserves organic search rankings, traffic, and link equity. Site
migrations are one of the highest-risk SEO events: incorrectly handled, they can cause
traffic drops of 20–80% that take months to recover. Done correctly, they are invisible
to rankings.

**The rule:** 70% of successful migrations are planning, 30% are execution.

## Migration types covered

- **Domain migration** — moving from one domain to another (domain change, rebrand)
- **HTTPS migration** — HTTP to HTTPS (should be complete for all sites; see note)
- **URL restructuring** — changing URL patterns, adding/removing categories, renaming slugs
- **CMS migration** — moving from one CMS to another (WordPress to Shopify, custom to WP)
- **Subdomain consolidation** — merging `blog.example.com` into `example.com/blog`
- **Protocol + domain change** — HTTP to HTTPS + domain change simultaneously
- **Site redesign** — new design that changes URLs, navigation, or page structure

> **HTTPS migration** is a standard prerequisite for all sites. If the site is not yet
> on HTTPS, migrate to HTTPS first, separately from any other migration. Do not combine
> multiple migration types in a single launch if avoidable.

## When to use this skill

- Planning a website redesign that will change URLs.
- Rebranding and changing domain names.
- Moving from one CMS to another.
- After a migration has caused a ranking drop (recovery mode).
- Merging multiple domains into one.
- Cleaning up URL structure after years of inconsistent naming.

## Before you start

Take a full pre-migration inventory first: crawl every indexable URL, export top
pages by traffic and the keywords each ranks for (GSC and analytics), and snapshot
current rankings. You cannot build a redirect map or prove recovery without this
baseline — and once the old site is gone, it is unrecoverable.

## Pre-migration phase (4–8 weeks before launch)

**Step 1: Organic traffic inventory**

The most important pre-migration task: know exactly what you stand to lose.

From Google Analytics 4 (organic segment), export:
- All landing pages receiving organic traffic in the last 12 months
- Traffic volume per page (sessions)
- Conversion rate or goal completions per page

From Google Search Console, export:
- All indexed URLs (Coverage report > All submitted pages)
- Top performing queries per URL (Performance > filter by page)
- All external links to the site (Links > External Links)

From a link tool (a backlink tool), export:
- All referring domains and their linking pages
- The specific URLs they link to (your receiving URLs)

This data is your **migration source of truth**. Every URL with organic traffic or
external links must be in your redirect map.

**Step 2: Full site crawl**

Run a complete a site crawl of the current site. Export all:
- Indexable URLs (200 status, no noindex)
- Internal links per URL
- Title tags and meta descriptions per URL
- Canonical tags

This crawl is the complete URL inventory that needs to survive the migration.

**Step 3: Build the redirect map**

Create a spreadsheet mapping every current URL to its post-migration destination:

| Current URL | New URL | Redirect type | Traffic (last 12mo) | Priority |
|---|---|---|---|---|
| /old-page | /new-page | 301 | 1,200 | High |

Rules:
- **301** for all permanent moves (standard for migrations).
- **Map to the closest content match** — not necessarily the same URL path. A product
  page that is discontinued should redirect to the category page, not the homepage.
- **Avoid homepage catch-all redirects** — sending all unmatched URLs to the homepage
  dilutes signals and frustrates users. Map each URL specifically.
- **Eliminate redirect chains now** — if A currently redirects to B, and B is moving
  to C, update the redirect to go A → C directly.
- **Prioritize by traffic and link equity** — every URL with external links must have a
  specific redirect. Traffic-generating pages must have specific redirects. Low-traffic,
  linkless pages can use the category catch-all as a last resort.

**Step 4: Staging environment testing**

Before launch, in the staging environment:
- Verify every redirect in the redirect map returns 301.
- Run a site crawler on the staging site with follow-redirects ON — verify the crawl
  finds all intended new URLs.
- Test critical pages for content parity (all content from old page is present on new
  page).
- Validate schema markup on key templates.
- Verify canonical tags are self-referencing on all new pages.
- Verify robots.txt is NOT set to noindex or disallow (common staging configuration
  that must not go to production).
- Test mobile version and Core Web Vitals on staging.

## Launch day checklist

- [ ] Redirect map deployed (test a sample of 10 redirects manually)
- [ ] robots.txt updated and verified (no noindex/disallow on production)
- [ ] XML sitemap updated with new URLs; old URLs removed
- [ ] Canonical tags verified self-referencing on new URLs
- [ ] Google Analytics 4 tracking confirmed on new URLs
- [ ] Google Search Console: new domain/URLs verified
- [ ] DNS TTL confirmed (for domain migrations: low TTL set 24–48 hours before launch)
- [ ] CDN cache cleared
- [ ] Developer team on standby for 4 hours post-launch

For **domain migrations specifically:** Add the old domain as a verified property in
GSC. Use the "Change of address" tool (Settings > Change of address) on the day of
migration. This signals the domain change to Google directly and accelerates the
re-crawl/re-index process.

## Post-migration monitoring (first 90 days)

**Week 1:**
- Monitor GSC daily: Coverage errors, manual actions, crawl stats
- Monitor GA4: organic traffic trend vs. pre-migration baseline
- Check GSC URL Inspection on 10–15 high-priority new URLs (confirm indexed)
- Verify redirect chains haven't formed (A→B when B→C was already in place)
- Review 404s in GSC — any important pages missing from redirect map?

**Weeks 2–4:**
- GSC: Are new URLs being indexed? Check Coverage > Indexed count growth.
- GA4: Organic sessions trending toward pre-migration levels?
- Rank tracker: Priority keyword positions — are they recovering?
- a re-crawl: Any redirect chains or broken internal links created?

**Month 2–3:**
- If traffic has not recovered by 60–70% within 30 days, investigate:
  - Missing redirects (404s with traffic)
  - Internal links still pointing to old URLs
  - Content that was lost or not fully migrated
  - Technical issues on new platform (CWV, JS rendering, indexation)
  - New site was slower or had worse UX (CWV regression)

## Recovery if rankings dropped after migration

If you are in recovery mode after a poorly executed migration:

1. **Identify the scope** — GA4 organic traffic drop % and start date; which pages
   lost most traffic (Traffic by landing page, filtered to organic).
2. **Find missing redirects** — GSC Coverage > "Not found (404)"; check which have
   significant impressions. Add 301 redirects immediately.
3. **Fix redirect chains** — every chain hop dilutes equity. A → B → C should become
   A → C directly.
4. **Check content parity** — was any content lost in the migration? Compare old
   Wayback Machine snapshots to new pages for key pages.
5. **Resubmit sitemaps** — ensure all new URLs are in the sitemap and submitted to GSC.
6. **Request indexing** for top-priority new URLs via GSC URL Inspection.
7. **Update external links where possible** — reach out to high-authority referring
   domains to update their links to the new URL (removes redirect hop).
8. **Wait** — even with all fixes applied, full traffic recovery typically takes 2–4
   months. The next Google core update often triggers the final recovery.

## Output format

1. **Migration risk assessment** — pre-migration organic value at risk (total traffic +
   link equity).
2. **Redirect map** (as spreadsheet or table) — all current URLs → new URLs, type, priority.
3. **Pre-launch checklist** — checklist status for each verification item.
4. **Launch day runbook** — step-by-step sequence for launch day with rollback triggers.
5. **Post-migration monitoring schedule** — specific checks and metrics to review at
   Day 1, Week 1, Week 2, Month 1, Month 3.
6. **Recovery plan** (if in post-migration recovery) — prioritized fix list with expected
   traffic recovery timeline.

## Tool: Redirect Checker

Trace redirect hops for the old-URL list and flag chains, loops, and bad endpoints:

```bash
python scripts/redirect_checker.py --file old_urls.txt
```

> Optional. Confirms every old URL 301s to its destination in a single hop. Requires
> Python 3 (standard library only).

## Template

Build the redirect map in [templates/redirect-map.md](templates/redirect-map.md) — the migration source of truth, with pre-launch checks.

## Common pitfalls

- **Launching without a complete URL-to-URL 301 map.** Missed redirects, or many-to-one redirects to the homepage, erase equity.
- **Redirect chains** (old → interim → new) instead of direct old → new hops.
- **Migrating on a Friday or in peak season,** leaving no runway to catch and fix indexation problems.
- **Forgetting non-page assets** — images, PDFs, sitemaps, robots.txt, hreflang — and leaving the staging site indexable.
- **Declaring success in week one.** Migration dips are normal; judge recovery over 4–8 weeks against the pre-migration baseline.

## Related Skills

- **technical-seo-audit** — pre-migration baseline and post-migration health check.
- **site-architecture** — URL restructuring as part of migration.
- **crawl-budget-management** — crawl behavior changes after migration.
- **internal-linking** — update internal links to point to new URLs, not redirects.
- **seo-tracking-setup** — verifying tracking continuity across the migration.
