---
name: core-web-vitals
description: >-
  Diagnose and fix Core Web Vitals issues — LCP (loading), INP (interactivity), and CLS
  (visual stability). Covers field data vs. lab data interpretation, root cause
  identification per metric, prioritized fix recommendations, and post-fix validation.
  Works for any site and any tech stack. Use when the request is to improve page speed,
  fix Core Web Vitals, improve LCP slash INP slash CLS scores, diagnose slow pages,
  pass Google's page experience signals, or fix performance issues hurting rankings.
  Trigger on: "improve core web vitals", "fix LCP", "fix INP", "fix CLS", "page speed
  optimization", "improve page experience score", "site is too slow", "Google says
  pages need improvement", or "CWV failing in Search Console".
  Pairs with `image-seo`, `javascript-seo`, and `mobile-seo`.
metadata:
  version: 0.1.0
---

# Core Web Vitals

This skill diagnoses and remediates **Core Web Vitals (CWV) failures** — the three
Google ranking signals measuring real user experience: LCP (loading), INP (interactivity),
and CLS (visual stability). They are an official ranking signal, and Google judges them on
the **mobile 75th-percentile of real-user field data** — so what matters is what real
visitors experience, not a lab score on a fast laptop.

See [../../references/core-web-vitals-reference.md](../../references/core-web-vitals-reference.md)
for complete thresholds, metric definitions, and the full fix checklist.

## When to use this skill

- GSC Core Web Vitals report shows URLs in "Poor" or "Needs Improvement."
- PageSpeed Insights scores are below 70 on mobile.
- A ranking drop coincides with a performance regression.
- Pre-launch performance validation for a new site or redesign.
- After deploying new features, scripts, or images that may have degraded performance.

## Before you start

Identify the site URL and the specific templates or page types affected (homepage,
product page, blog post, category page). Different templates often have different CWV
failures and require separate fixes.

Distinguish **field data** (CrUX — real users, used for ranking) from **lab data**
(Lighthouse/PageSpeed Insights — simulated, for diagnosis). A page can pass lab tests
but fail field data if real-world conditions differ (slow connections, JavaScript
hydration, third-party scripts).

## Diagnostic workflow

### Step 1: Identify failing templates

In Google Search Console: go to Experience > Core Web Vitals > Mobile report.
- Note which URL groups are in "Poor" (red) — fix immediately.
- Note which are in "Needs Improvement" (orange) — fix within 30 days.
- Click into a URL group to see the top contributing pages.

### Step 2: Run PageSpeed Insights on representative URLs

For each failing template, run `pagespeed.web.dev` on 2–3 representative URLs.
- Use mobile scores (mobile-first indexing makes these the ranking signal).
- Note the specific opportunities and diagnostics flagged.
- Identify the **LCP element** (the image or text block that triggers LCP).
- Identify **long tasks** (INP root causes).
- Identify **layout shift sources** (CLS root causes).

### Step 3: Deep-dive diagnosis by metric

**LCP diagnosis:**
1. Open Chrome DevTools > Performance panel > record a page load.
2. In the timeline, find the LCP annotation. What element triggered it?
3. Check: Was the LCP image preloaded? Was it lazy-loaded? What was TTFB?
4. Check `<link rel="preload">` in `<head>` for the LCP element.
5. Verify the LCP image has no `loading="lazy"` attribute.

**INP diagnosis:**
1. Open Chrome DevTools > Performance panel > click on UI elements to simulate interactions.
2. Look for "Long Tasks" (red blocks) in the main thread during interactions.
3. Check which event listeners fire on click/tap.
4. Look for React/Angular/Vue re-renders triggered by the interaction.
5. Identify any third-party scripts loading on interaction.

**CLS diagnosis:**
1. Open Chrome DevTools > Performance panel > record page load.
2. Filter for "Layout Shift" events in the timeline.
3. Note which elements shifted and what caused each shift.
4. Check: images without `width`/`height`? Ads without reserved space? Font swap?

### Step 4: Apply fixes by metric

Consult [../../references/core-web-vitals-reference.md](../../references/core-web-vitals-reference.md)
for the fix priority order per metric. Standard high-impact fixes:

**LCP — highest impact:**
- Preload the LCP image: `<link rel="preload" as="image" href="hero.webp">`
- Convert images to WebP/AVIF.
- Remove `loading="lazy"` from above-the-fold images.
- Improve TTFB: upgrade hosting tier, implement server caching, add CDN.
- Defer non-critical JavaScript with `defer` or `async` attributes.
- Inline critical CSS for above-the-fold content.

**INP — highest impact:**
- Break up long JavaScript tasks using `setTimeout` with 0ms delay or `scheduler.yield()`.
- Reduce main-thread work: move heavy computation to Web Workers.
- Defer third-party scripts (chat widgets, tag managers) until after first interaction.
- Reduce DOM size: aim under 1,400 nodes on complex pages.
- Debounce/throttle expensive event handlers (scroll, resize, input).

**CLS — highest impact:**
- Add `width` and `height` attributes to every `<img>` tag.
- Reserve space for ads: `min-height: 250px` on ad containers before ads load.
- Use `font-display: optional` to prevent font-swap layout shifts.
- Avoid inserting DOM elements above existing content after page load.
- Use CSS `aspect-ratio` for responsive images and video containers.

### Step 5: Validate fixes

- Re-run PageSpeed Insights and confirm lab score improvement.
- Check Chrome DevTools for the specific issue resolved.
- Allow 28 days for CrUX field data to reflect changes (Google uses a rolling 28-day
  window of real user data).
- Verify in GSC CWV report that URL groups move from Poor → Needs Improvement → Good.

## Priority by page template

Not all pages have equal traffic. Focus CWV fixes in this order:
1. Homepage (highest traffic, most indexed links)
2. Top organic landing pages (from GA4: top pages by organic sessions)
3. Category / product pages (for ecommerce — highest revenue impact)
4. Blog post templates (often largest group of pages by count)

Fixing the template fixes all pages on that template simultaneously.

## Output format

For each failing template, deliver:

1. **CWV scores** — current field data (CrUX from GSC) and lab data (PageSpeed Insights)
   for LCP, INP, and CLS.
2. **Root cause per metric** — specific element, script, or resource causing the failure.
3. **Prioritized fix list** — specific code or configuration changes, ordered by impact.
4. **Implementation notes** — CMS-specific guidance if relevant (WordPress: use a caching plugin,
   a performance plugin; Shopify: check app scripts; React: use Suspense, lazy loading).
5. **Expected improvement** — rough estimate of score improvement per fix.
6. **Validation steps** — how to confirm the fix worked before deploying to production.

## Tool: CWV Snapshot

Quick CWV field data lookup using the PageSpeed Insights API:

```bash
python scripts/cwv_snapshot.py --url https://example.com/page
```

> Optional. Requires Python 3. Outputs LCP, INP, CLS field data from CrUX if available.
> For accurate diagnosis, always run Chrome DevTools alongside automated tools.

## Common pitfalls

- **Optimizing lab scores while field data stays Poor.** Google ranks on real-user (CrUX) field data, not a Lighthouse run on a fast laptop.
- **Lazy-loading the LCP image.** `loading="lazy"` on the hero element delays the exact metric you're trying to improve.
- **Chasing a perfect 100.** CWV is pass/fail at thresholds; pushing LCP from 2.4s to 1.2s earns nothing extra.
- **Treating CWV as a major ranking lever.** It is a tiebreaker among relevant results, not a substitute for content and links.
- **Fixing one URL and assuming the template is done.** Field data is aggregated per template and lags ~28 days behind your change.

## Related Skills

- **technical-seo-audit** — overall technical health including CWV.
- **mobile-seo** — mobile-first performance and usability.
- **javascript-seo** — JavaScript rendering issues that inflate INP and LCP.
- **image-seo** — image optimization for LCP and page weight.
