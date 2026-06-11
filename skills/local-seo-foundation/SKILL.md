---
name: local-seo-foundation
description: >-
  Build the local SEO foundation — local keyword research, NAP consistency, local
  content strategy, local link building, proximity and prominence factors, multi-location
  strategy, and local ranking factors. Companion to google-business-profile and
  local-citations-reviews. Use when the request is to set up local SEO, improve local
  search rankings, dominate local search, build NAP consistency, develop a multi-location
  SEO strategy, rank in the local pack, or create a local SEO plan from scratch. Trigger
  on: "local SEO", "rank locally", "local search", "near me searches", "local pack",
  "local business SEO", "NAP consistency", "multi-location SEO", "local keyword
  research", or "local SEO strategy".
  Pairs with `google-business-profile`, `local-citations-reviews`, and `schema-markup`.
metadata:
  version: 0.1.0
---

# Local SEO Foundation

This skill builds the **local SEO strategy and foundation** for businesses that serve
customers in specific geographic areas. Local SEO operates through two distinct result
types: the **Local Pack** (the map + 3 listings at the top of local queries) and
**organic local results** (standard search results with local intent). Both require
specific signals; the Local Pack is dominated by Google Business Profile signals, while
organic local results respond to standard SEO factors with local content.

## When to use this skill

- A local business (single location or multi-location) wants to improve local search
  visibility.
- Setting up local SEO from scratch for a new business location.
- Building a local SEO strategy before optimizing Google Business Profile and citations.
- A multi-location business needs a consistent, scalable local SEO framework.
- Local pack rankings have declined and a diagnostic is needed.

## Before you start

Read `seo-foundation.md` for the business model and locations. Establish the single
canonical NAP (exact legal name, address format, phone) before anything else — every
downstream local task depends on it. Confirm whether this is a storefront, a service-area
business, or multi-location, since the strategy differs.

## Local ranking factors

**Local Pack ranking factors (in priority order):**

| Factor | Weight | Primary Signal |
|---|---|---|
| **Relevance** | Highest | GBP category, business description, keyword matching |
| **Distance** | High | Proximity of the business to the searcher |
| **Prominence** | High | Review count, rating, links, online mentions |
| **Review signals** | High | Quantity, recency, rating, response rate |
| **Citation consistency** | Medium | NAP consistency across directories |
| **Behavioral signals** | Medium | Click-through rate, driving directions, calls from listing |
| **Website signals** | Medium | Local landing page relevance, on-page signals |
| **Link authority** | Medium | Local and niche links to the website |

**Organic local results** respond to standard SEO ranking factors (relevance, authority,
E-E-A-T, Core Web Vitals) applied to location-specific content.

## Step 1: Local keyword research

Local search queries have three dominant patterns:

**"Near me" / proximity queries:** "plumber near me", "coffee shop near me"
→ Primarily won through GBP proximity and prominence. Content strategy has limited impact.

**City-based queries:** "divorce lawyer Austin TX", "best pizza Chicago"
→ Won through dedicated local landing pages + GBP + local citations.

**Service + location modifier:** "HVAC repair [city]", "SEO agency [city]"
→ Won through location pages with specific service content.

**Local keyword research process:**

1. Identify the core service/category terms the business provides.
2. For each core term, add location modifiers: city name, neighborhood names, metro area
   terms, county, "near me" variants.
3. Use Google Keyword Planner or another keyword tool with location targeting set to the
   target market. Pull search volume for each combination.
4. Assess search intent: informational (blog content), commercial investigation (service
   comparison page), transactional (service/contact page).
5. Map keywords to pages. One page per unique city/service combination.

**Priority keyword categories:**
- High volume, high intent (transactional): service + city (primary target)
- Medium volume, commercial: best [service] + city, top [service] + city
- Informational local: "how to find [service] in [city]", local guides

## Step 2: NAP consistency

NAP stands for Name, Address, Phone. Consistency across all online mentions is a core
local ranking signal — inconsistencies create entity confusion in Google's local index.

**NAP standard:** Define the exact format to use everywhere:

```
Business Name: [Legal/DBA name — exact same every time]
Address: [Street number] [Street name], [Suite/Unit], [City], [State] [ZIP]
Phone: [Format consistently — (555) 555-5555 or 555-555-5555, pick one]
Website: https://www.example.com [always include protocol]
```

**Common NAP inconsistencies that cause problems:**
- "St." vs. "Street", "Ave" vs. "Avenue"
- Business name variations ("ACME Corp" vs. "ACME Corporation" vs. "ACME")
- Old phone numbers or moved-location addresses still on old listings
- Suite number included in some places, omitted in others
- Website URL with and without www

**NAP audit process:**
1. Google the business name + city to find all current mentions.
2. Search "business name [old address]" or "business name [old phone]" for stale data.
3. Check the top 20 citation sources (see **local-citations-reviews**).
4. Document all inconsistencies in a NAP correction spreadsheet.
5. Correct via the platform's edit/owner tools. Highest priority: GBP, Yelp, Bing,
   Apple Maps, Facebook, and top industry directories.

## Step 3: Local landing pages

For each city + service combination that has search volume, build a dedicated landing page.

**Local landing page requirements:**

| Element | Requirement |
|---|---|
| **URL** | `/[city-name]/[service-name]/` or `/[service-name]-[city-name]/` |
| **H1** | Service + city name (match primary keyword) |
| **Unique content** | Written specifically for this location — not a copy/paste template with the city name swapped |
| **Local proof** | Specific customer references, local landmarks, local testimonials |
| **LocalBusiness schema** | With full address, phone, geo coordinates for this location |
| **NAP in footer or contact section** | On-page NAP matching GBP and citations |
| **Map embed** | Google Maps embed for the location |
| **CTA** | Clear call to action with phone number or contact form |
| **Internal links** | Links to/from service pages and other local pages |

**Unique content requirement:** Google detects near-duplicate local landing pages (the
same content with "Austin" swapped for "Dallas"). Each page must have genuinely unique
local content — even 2–3 paragraphs of truly local information (local case study, local
event mention, neighborhood context) significantly differentiates the page.

## Step 4: Local link building

Local links — backlinks from geographically relevant sites — are strong local ranking
signals. They confirm the business's physical footprint in the target area.

**Local link sources:**

- **Local chambers of commerce** — join and get listed; high-trust local authority links
- **Local business associations** and industry groups in the city
- **Local news sites** — pitching local story angles or newsjacking local events
- **Local event sponsorships** — sponsoring local events often earns a link from the
  event website
- **Local partner businesses** — complementary local businesses willing to cross-link
  (a wedding photographer linking to a florist, etc.)
- **Local directories** specific to the city or metro area
- **University or school outreach** — if the business has any connection to local
  education (speakers, suppliers, alumni network)
- **Community organizations** — nonprofit and civic organization pages often list
  local business supporters

**For multi-location businesses:** Build local links for each target city separately.
A link from the Austin Chamber of Commerce helps the Austin location; it does not help
the Dallas location.

## Step 5: Multi-location strategy

For businesses with multiple locations:

**Separate location pages** — each location needs its own dedicated URL, not a shared
location page. Use a consistent URL structure: `/locations/[city-name]/` or
`/[city-name]-[service]/`.

**Separate GBP listings** — each physical location requires its own verified Google
Business Profile. Service Area Businesses (SABs) that don't serve customers at a
physical address use a hidden address.

**Consistent branding, location-specific content** — page structure and branding
consistent across all locations; content specific to each location (local testimonials,
local team members, local service area notes).

**Schema for each location** — separate LocalBusiness schema with unique address and
geo coordinates per location.

**Do not:** Use location parameters (`?location=austin`) for multi-location pages.
Use clean sub-paths (`/austin/`). Parameter-based URLs are less crawlable and harder
to optimize.

## Step 6: Measuring local SEO performance

| Metric | Tool | Frequency |
|---|---|---|
| Local pack position (by city + service keyword) | a local rank tracker | Weekly |
| GBP views, calls, direction requests | Google Business Profile Insights | Weekly |
| Organic local traffic (by location page) | GA4, organic channel | Monthly |
| Local ranking keyword count | a citation management tool | Monthly |
| Citation accuracy score | a citation management tool, a citation management tool | Quarterly |
| Review count and rating trend | GBP, a citation management tool | Weekly |

## Output format

1. **Local keyword map** — service × location keyword matrix with volume and intent.
2. **NAP standard definition** — canonical NAP format to use everywhere.
3. **NAP audit results** — inconsistencies found + prioritized correction list.
4. **Local landing page template** — brief for creating unique location + service pages.
5. **Local link building targets** — chambers, associations, local directories, and
   partner outreach list for each priority market.
6. **Multi-location strategy** (if applicable) — URL structure, GBP listing plan,
   content differentiation approach.
7. **Local KPI dashboard setup** — tracking plan for local pack and organic performance.

## Template

Track NAP and listings in [templates/nap-citation-tracker.md](templates/nap-citation-tracker.md) — canonical NAP plus a tiered citation checklist.

## Common pitfalls

- **Inconsistent NAP across the site, GBP, and citations** — the most common cause of weak local rankings.
- **Near-duplicate location pages** (one template, city name swapped) that Google treats as thin; each needs genuinely local content.
- **Targeting "near me" with on-page copy.** Proximity and GBP prominence drive those queries, not body text.
- **One GBP or one shared page for multiple locations** instead of a dedicated, verified listing and page per location.
- **Treating local and organic as the same game** — the Local Pack and organic results rank on different signals.

## Related Skills

- **google-business-profile** — the GBP optimization that powers Local Pack rankings.
- **local-citations-reviews** — citation building and review strategy.
- **schema-markup** — LocalBusiness schema for all location pages.
- **entity-seo** — entity signals that support local prominence.
- **seo-foundation** — business context, location, and target market.
