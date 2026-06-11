---
name: seo-tracking-setup
description: >-
  Set up the complete SEO measurement stack — GA4 configuration for organic traffic
  analysis, Google Search Console property setup, rank tracking tool configuration,
  conversion goal tracking, SEO-specific segments and reports, UTM framework, and
  measurement stack validation. Use when the request is to set up SEO tracking, configure
  GA4 for SEO, set up GSC, choose and configure rank tracking tools, set up keyword
  tracking, build an SEO dashboard, configure SEO conversions in analytics, or start
  measuring SEO performance from scratch. Trigger on: "set up SEO tracking", "GA4 SEO
  setup", "Search Console setup", "rank tracking setup", "SEO measurement",
  "SEO analytics setup", "organic traffic tracking", "SEO dashboard",
  "configure GA4 for SEO", or "start tracking SEO".
  Pairs with `search-console-mastery`, `seo-reporting-roi`, and `seo-foundation`.
metadata:
  version: 0.1.0
---

# SEO Tracking Setup

This skill builds the **complete SEO measurement stack** — from analytics configuration
and rank tracking to conversion attribution and dashboard setup. Effective SEO requires
measuring both the leading indicators (rankings, impressions, clicks) and the business
outcomes (leads, revenue, assisted conversions) that justify the investment.

See [../../references/seo-kpi-reference.md](../../references/seo-kpi-reference.md) for
the full KPI framework and reporting cadence.

## When to use this skill

- Starting SEO for a new site and setting up measurement from scratch.
- Inheriting an existing site where tracking is missing, broken, or incomplete.
- Migrating from GA Universal Analytics to GA4.
- Adding rank tracking or improving the existing tracking stack.
- Needing to connect SEO performance to business outcomes (revenue, leads).
- Building the measurement foundation before starting any SEO work (required first step).

## Before you start

Confirm access (or get it) to Google Analytics, Google Search Console, and whatever
rank tracker the org uses — you can't set up measurement you can't reach. Read
`seo-foundation.md` for the conversion events and priority keywords the tracking must
capture.

## Step 1: Google Analytics 4 (GA4)

GA4 is the standard analytics platform for measuring organic traffic, behavior, and
conversion outcomes.

### GA4 property setup

1. Create a GA4 property in Google Analytics (analytics.google.com).
2. Add a data stream for the website.
3. Install the GA4 tracking tag:
   - Directly via `gtag.js` in the `<head>` (developer implementation)
   - Via Google Tag Manager (recommended — easier to manage additional tags later)
4. Verify the tag is firing via GA4 Realtime report.

### GA4 configuration for SEO

**Organic traffic filter:**
Create a GA4 custom channel group or use the default "Organic Search" channel. Verify
that Google organic is correctly attributed (not lumped into "direct" due to missing
campaign data).

**Conversion events:**
Define and configure all primary conversion events for the business:
- Lead form submissions: Mark `form_submit` event as a key event (conversion)
- E-commerce: Enable GA4 Enhanced Ecommerce; mark `purchase` as a conversion
- Phone calls: Use call tracking software (call-tracking software) that pushes events to GA4
- Newsletter signups, free trial signups, account creation: configure as conversions

**SEO-specific reports to build in GA4:**
- **Organic landing page report:** Landing page × organic channel × sessions × conversions
- **Organic traffic trend:** Week-over-week and month-over-month organic sessions
- **New vs. returning users (organic):** Understanding organic audience composition
- **Geo report (organic):** Which countries/cities drive organic traffic

**GA4 explorations for SEO:**
Use GA4 Explore → Funnel report to understand the organic user path from landing page
to conversion. This identifies which organic landing pages have the best conversion rates
and which are traffic-heavy but conversion-poor.

### UTM framework for SEO

While organic traffic is auto-attributed in GA4, use UTM parameters for non-standard
organic sources:
- Google Discover traffic: `utm_source=google&utm_medium=discover`
- Email newsletters with organic content links: `utm_source=newsletter&utm_medium=email`

Do not use UTM parameters on standard organic search clicks — this overwrites organic
attribution with the UTM parameters.

## Step 2: Google Search Console (GSC)

GSC is the direct communication channel from Google to site owners and the only source
of accurate impression and click data from Google Search.

### GSC property setup

1. Add the property at Google Search Console (search.google.com/search-console).
2. **Preferred property type:** Domain property (covers all subdomains and protocols).
   Format: enter `example.com` (not `https://www.example.com`).
3. Verify ownership via:
   - DNS TXT record (most reliable; survives site migrations)
   - HTML tag (quick but requires developer access)
   - Google Tag Manager (convenient if GTM is already installed)
4. Add all site variants as URL-prefix properties if they exist separately (www, non-www,
   http, https) and link them to the domain property.

### GSC configuration

**Sitemaps:** Submit the XML sitemap immediately after verification:
- GSC → Sitemaps → Add sitemap URL
- For large sites: submit the sitemap index file that references all sub-sitemaps

**Email alerts:** Configure GSC email alerts for:
- Manual action alerts
- Security issues
- Coverage errors spike

**User access:** Add all team members and stakeholders who need GSC access. Assign
appropriate permission levels (Owner/Full vs. Restricted).

### Key GSC sections to configure and review immediately

- **Coverage:** Review immediately for Excluded pages, Errors, and Valid with warnings.
- **Mobile Usability:** Check for issues on mobile (critical for Discover and mobile-first indexing).
- **Core Web Vitals:** See if Google has classified pages as "Poor" or "Needs Improvement."
- **Performance → Search:** Baseline click and impression data. Set date range to
  "Last 12 months" to establish a full-year baseline.

## Step 3: Rank tracking

Rank tracking monitors keyword positions over time — the leading indicator for organic
traffic and the most direct measurement of SEO work's impact.

### Keyword set selection

Don't track all keywords — track strategically:
- **Tier 1 (20–50 keywords):** Highest-priority commercial and navigational terms.
  These drive business outcomes. Track daily.
- **Tier 2 (50–200 keywords):** Core informational and category terms. Track daily or weekly.
- **Tier 3 (200–1000 keywords):** Long-tail and topic coverage tracking. Track weekly.

Include local keywords with specific city modifiers if local SEO is a priority.
Include mobile vs. desktop tracking if conversion behavior differs by device.

### Rank tracking tools setup

Choose based on scale and budget:
- A general **rank tracker** — daily positions, SERP-feature and competitor tracking.
- A **local rank tracker** — for local-pack and city-level position tracking.
- An **enterprise rank tracker** — for very large keyword sets (10,000+) and white-label reporting.

**Configuration:**
1. Import keyword list (Tier 1, 2, 3) from the keyword research deliverable.
2. Set target location: country + city for local keywords.
3. Configure device tracking: desktop and mobile (rankings differ).
4. Set up competitor tracking: add 3–5 primary organic competitors to track.
5. Configure weekly email digest reports.

### Rank tracking vs. GSC position data

- **GSC average position** = average ranking across all queries that showed impressions.
  Useful for aggregate trends; not useful for individual keyword monitoring.
- **Rank tracker position** = exact daily position for the specific keyword set you're
  tracking. More precise for keyword-level optimization work.

Use both: GSC for broad trend analysis; rank tracker for specific keyword monitoring.

## Step 4: Backlink monitoring

Set up alerts for significant changes in the backlink profile:
- **backlink-tool alerts:** New lost links from DR 30+ domains; new links from any domain
- **backlink-audit alerts:** New toxic links detected
- **Google Alerts:** Brand name mentions (for link reclamation)

## Step 5: Technical monitoring

**Uptime monitoring:** Use an uptime monitor to alert on downtime.
Downtime affects crawling and indexation.

**Site change monitoring:** a site-change monitoring tool monitor for changes to:
- robots.txt modifications
- Canonical tag changes
- Title tag changes
- Sitemap changes
Alert when these change unexpectedly (often a development regression).

**GSC Coverage monitoring:** Set up a weekly review cadence for the Coverage report.
An unexpected spike in "Excluded" or "Error" URLs requires investigation.

## Step 6: Measurement validation

After setup, validate that tracking is working correctly:

**GA4 validation:**
- Open GA4 Realtime report; visit the site in a browser; confirm the visit appears
- Trigger a test conversion; confirm it appears in GA4 Events
- Check that organic traffic is being attributed correctly (not all showing as "direct")

**GSC validation:**
- Confirm the sitemap is submitted and Google is processing it
- Confirm that pages are showing impressions in Performance within 1–2 weeks

**Rank tracker validation:**
- Confirm the keyword set is tracking; check that reported positions match live SERP
  results (manually spot-check 5–10 keywords)

## Output format

1. **GA4 setup checklist** — property, data stream, conversion events, custom reports.
2. **GSC setup checklist** — domain property, sitemap submission, alerts configured.
3. **Rank tracking configuration** — keyword list, location settings, competitor set,
   reporting cadence.
4. **Monitoring stack** — uptime, backlink alert, technical change monitoring.
5. **Measurement validation report** — confirmation that each tracking component is
   firing correctly.
6. **Baseline metrics** — snapshot of current organic sessions, click counts, average
   position across tier 1 keywords to measure against going forward.

## Common pitfalls

- **Tracking traffic but not conversions,** so you can measure activity but never prove business value.
- **Letting organic get misattributed to direct** (missing or overwritten campaign data), undercounting SEO.
- **Verifying GSC as a URL-prefix property** instead of a Domain property, splitting data across www/non-www/http/https.
- **Tracking thousands of keywords and watching none.** Pick a focused tier-1 set and actually review it.
- **Never validating the stack fires correctly** — set up tracking, then prove it with a test event.

## Related Skills

- **search-console-mastery** — advanced GSC usage and analysis.
- **seo-reporting-roi** — how to build the reporting layer on top of this data.
- **seo-foundation** — the seo-foundation.md document is updated with tracking URLs.
- [seo-kpi-reference](../../references/seo-kpi-reference.md) — the KPI framework this tracking setup supports.
