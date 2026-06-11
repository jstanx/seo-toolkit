---
name: mobile-seo
description: >-
  Optimize for mobile-first indexing — responsive design, content parity, mobile
  usability, tap targets, font sizes, mobile Core Web Vitals, and mobile SERP features.
  Works for any site and any CMS. Use when the request is to optimize for mobile search,
  fix mobile usability errors, improve mobile rankings, ensure content parity between
  desktop and mobile, fix mobile Core Web Vitals, or audit mobile SEO readiness. Trigger
  on: "mobile SEO", "mobile-first indexing", "mobile usability errors", "responsive
  design for SEO", "Google mobile-first", "mobile rankings", "fix mobile issues
  in Search Console", "content missing on mobile", or "mobile page experience".
  Pairs with `core-web-vitals`, `image-seo`, and `technical-seo-audit`.
metadata:
  version: 0.1.0
---

# Mobile SEO

This skill ensures the site is fully optimized for **mobile-first indexing** — Google
uses the mobile version of a page as the primary basis for crawling, indexing, and
ranking. If the mobile experience is poor, rankings are poor, no matter how good the
desktop version is.

## When to use this skill

- GSC Mobile Usability report shows errors or warnings.
- Mobile CWV scores are significantly worse than desktop scores.
- Rankings have dropped on mobile queries.
- The site uses a separate mobile subdomain (m.example.com) that may lack content parity.
- A redesign is being planned and mobile experience needs to be built in from the start.
- Responsive design has been implemented but needs a SEO audit.

## Before you start

Google indexes the mobile version of every site, so audit what Googlebot Smartphone
sees — not the desktop layout. Check GSC for mobile usability issues and confirm content
parity: anything hidden, trimmed, or lazy-loaded only on mobile may be invisible to
indexing.

## Mobile-first indexing: what it means

Google primarily uses the mobile version of pages for ranking. Specifically:
- Googlebot uses a **mobile Chromium user agent** for crawling.
- If your mobile version has less content than desktop, that content may not be indexed.
- If your mobile site blocks crawlers differently than desktop, pages may be excluded.
- Mobile CWV scores (at the 75th percentile of real users) are the scores Google uses
  for the Page Experience ranking signal.

**Critical implication:** Content hidden in tabs, accordions, or omitted on mobile is
treated as lower-priority content for ranking purposes. Text visible only on desktop
is at risk of not being indexed at all.

## Responsive design vs. separate mobile site

| Approach | SEO recommendation | Notes |
|---|---|---|
| **Responsive design** | Strongly preferred | Single URL, single codebase; no content parity issues; no duplicate content risk |
| **Dynamic serving** | Acceptable | Same URL, different HTML per device; requires correct `Vary: User-Agent` header |
| **Separate mobile subdomain (m.site.com)** | Avoid for new builds; maintain carefully if existing | Risk of content parity gaps; requires `rel="alternate"` and `rel="canonical"` cross-linking; two crawl paths |

For any site still on a separate mobile subdomain: audit for content parity (every
piece of content on desktop must be on mobile) and ensure proper cross-referencing.

## Mobile usability audit

**Step 1: GSC Mobile Usability report**
Go to Google Search Console > Experience > Mobile Usability. Review and fix:

- **Text too small to read** — body font must be at least 16px (CSS); avoid `font-size`
  set in px for body text without a responsive viewport.
- **Clickable elements too close together** — tap targets must be at least 48×48px with
  at least 8px of spacing between interactive elements (links, buttons, inputs).
- **Content wider than screen** — caused by fixed-width elements (images, tables, divs
  with fixed pixel widths) not respecting the viewport. Use `max-width: 100%` on images
  and tables.
- **Viewport not configured** — every page must include:
  `<meta name="viewport" content="width=device-width, initial-scale=1">`

**Step 2: Manual mobile check**
Open Chrome DevTools > Device Toolbar (Ctrl+Shift+M). Test at 375px width (iPhone SE
/ common small screen) and 414px (larger phones).

Check:
- Navigation accessible and usable (hamburger menus open correctly)
- Images display correctly and don't overflow
- Forms are usable (labels visible, inputs large enough to tap)
- No horizontal scrolling required
- No intrusive interstitials blocking content access (pop-ups covering the full screen
  on page load are a violation of Google's Intrusive Interstitials policy)

**Step 3: Content parity check**
For a sample of important pages, compare desktop vs. mobile:
- All body text present on mobile?
- All internal links present on mobile?
- Images present (not hidden on mobile via CSS display:none)?
- Structured data (schema) applied to mobile HTML? (If separate mobile site, schema
  must be on both versions)
- Title tag and meta description identical on both?

Content visible only on desktop is at risk of not being ranked.

## Mobile Core Web Vitals

Mobile CWV scores are typically worse than desktop due to:
- Less processing power on mobile devices
- Slower network connections (3G/4G vs. WiFi)
- Larger layout shift from ads and banners on mobile viewports
- Touch interaction latency differences

Refer to [../../references/core-web-vitals-reference.md](../../references/core-web-vitals-reference.md)
and the **core-web-vitals** skill for full optimization guidance.

**Mobile-specific CWV issues:**
- **LCP:** Hero images often larger than needed at mobile viewport; use responsive images
  with `srcset` to serve correctly sized images per device.
- **INP:** Touch event handlers may have more latency than click handlers on mobile.
  Test on real devices, not just DevTools emulation.
- **CLS:** Ads and banners often reflow on mobile viewport sizes differently than desktop;
  test layout stability specifically on mobile.

**Using `srcset` for mobile-optimized images:**
```html
<img
  src="hero-800w.webp"
  srcset="hero-400w.webp 400w, hero-800w.webp 800w, hero-1200w.webp 1200w"
  sizes="(max-width: 400px) 400px, (max-width: 800px) 800px, 1200px"
  alt="Descriptive alt text"
  width="800"
  height="450"
>
```

## Intrusive interstitials

Google's Intrusive Interstitials policy penalizes pages that show interstitials
(pop-ups) that block content access on mobile. These are acceptable:
- Legal age verification
- Cookie consent dialogs (legal requirement)
- Login walls for paywalled content
- Small banners that don't cover main content

These are not acceptable (and can suppress rankings):
- Full-screen pop-ups appearing immediately on page load
- Pop-ups that appear above the fold before content is visible
- Interstitials covering the entire screen that require dismissal

## Local mobile search considerations

A large share of mobile searches carry local intent, and "near me" queries are
overwhelmingly mobile. For local businesses:
- Ensure click-to-call phone number is in `<a href="tel:+1...">` format (tappable)
- Display business hours prominently above the fold on mobile
- Google Maps embed should be mobile-responsive
- Address should be in structured text (not an image)

## Output format

1. **GSC Mobile Usability status** — count and types of errors; affected URL count.
2. **Content parity audit** — specific content differences between desktop and mobile.
3. **Mobile CWV scores** — current LCP, INP, CLS (field data from GSC + lab data from
   PageSpeed Insights, mobile mode).
4. **Viewport and tap target fixes** — specific elements to fix.
5. **Responsive image implementation** — `srcset` recommendations for hero images.
6. **Intrusive interstitial check** — any violations and recommendations.
7. **Prioritized fix list** — ordered by impact on mobile rankings.

## Common pitfalls

- **Serving less content on mobile than desktop.** Under mobile-first indexing the mobile version *is* the indexed version — parity gaps cost rankings.
- **Intrusive interstitials and pop-ups** that cover content on entry, which Google specifically demotes on mobile.
- **Tap targets and font sizes that fail mobile usability,** hurting engagement even when the content is fine.
- **Treating a separate m-dot site as free** — it doubles URL, canonical, and hreflang maintenance and is a frequent error source.
- **Assuming "responsive" equals "fast."** Responsive layouts can still ship desktop-weight images and bundles to phones.

## Related Skills

- **core-web-vitals** — mobile CWV optimization in depth.
- **technical-seo-audit** — full technical health including mobile usability.
- **image-seo** — responsive images and `srcset` for mobile performance.
- **local-seo-foundation** — mobile local search optimization.
