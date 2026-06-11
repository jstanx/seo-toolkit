# Core Web Vitals Reference

Quick-reference for all three Core Web Vitals (CWV) metrics, thresholds, common failure causes, and fix priorities. Used by the **core-web-vitals** skill and referenced by **technical-seo-audit** and **mobile-seo**.

Google embeds CWV in its ranking algorithm. As of 2026, all three metrics are active ranking signals evaluated from the Chrome User Experience Report (CrUX) — real user data, not lab measurements.

---

## The Three Metrics

### LCP — Largest Contentful Paint

**What it measures:** Loading performance — the render time of the largest image or text block visible in the viewport.

| Rating | Threshold |
|---|---|
| Good | ≤ 2.5s |
| Needs Improvement | 2.5s – 4.0s |
| Poor | > 4.0s |

**What triggers it:** Hero images, large background images, `<h1>` text blocks, `<video>` poster images.

**Top causes of failure:**
- Unoptimized images (wrong format, not compressed, wrong size)
- LCP element loaded lazily (should be eager-loaded / preloaded)
- Slow server response time (TTFB > 800ms)
- Render-blocking CSS or JavaScript delaying first meaningful paint
- Third-party scripts blocking critical rendering path
- No CDN or images served from slow origin

**Fix priority order:**
1. Eliminate render-blocking resources (defer non-critical JS, inline critical CSS)
2. Preload the LCP element (`<link rel="preload" as="image">`)
3. Convert images to WebP/AVIF; compress to minimum acceptable quality
4. Improve TTFB (server-side: hosting upgrade, caching layer, CDN)
5. Remove lazy-loading from above-the-fold images
6. Implement resource hints (preconnect to external fonts/scripts)

---

### INP — Interaction to Next Paint

**What it measures:** Responsiveness — the latency between a user interaction (click, tap, key press) and the next visual update. Replaced FID (First Input Delay) in March 2024.

| Rating | Threshold |
|---|---|
| Good | ≤ 200ms |
| Needs Improvement | 200ms – 500ms |
| Poor | > 500ms |

**What triggers it:** Any user interaction — clicks, form inputs, menu opens, filter selections.

**Top causes of failure:**
- Long JavaScript tasks blocking the main thread (Long Tasks > 50ms)
- Heavy event handlers executing synchronously
- Excessive DOM size (> 1,400 nodes significantly impacts INP)
- Third-party scripts executing on interaction
- Non-optimized React / Angular re-renders on state change
- Input event listeners doing too much work

**Fix priority order:**
1. Identify long tasks using Chrome DevTools Performance panel or PageSpeed Insights
2. Break up long tasks: use `setTimeout`, `scheduler.yield()`, or requestIdleCallback
3. Defer third-party script execution until after first user interaction
4. Reduce DOM size; virtualize long lists
5. Optimize event handlers (debounce, reduce computation)
6. Use Web Workers for heavy computation off the main thread

---

### CLS — Cumulative Layout Shift

**What it measures:** Visual stability — the sum of all unexpected layout shifts during the page lifecycle. A layout shift occurs when a visible element moves without user-initiated action.

| Rating | Threshold |
|---|---|
| Good | ≤ 0.1 |
| Needs Improvement | 0.1 – 0.25 |
| Poor | > 0.25 |

**What triggers it:** Any visual element moving after initial render: banners, images, fonts, ads, embeds.

**Top causes of failure:**
- Images without `width` and `height` attributes (no space reserved)
- Ads, embeds, iframes loaded without reserved space
- Web fonts causing FOUT/FOIT (flash of unstyled/invisible text) that shifts layout
- Dynamically injected content above existing content
- Late-loading banners (cookie consent, promotional banners) inserted in-flow

**Fix priority order:**
1. Add explicit `width` and `height` to all `<img>` tags
2. Reserve space for ads, embeds, and iframes with CSS `aspect-ratio` or fixed dimensions
3. Use `font-display: optional` or `font-display: swap` with fallback font size matching
4. Move dynamic banners to fixed-position or out-of-flow containers
5. Preload critical fonts with `<link rel="preload">` + correct MIME type
6. Avoid inserting content above existing DOM nodes after page load

---

## Measurement Tools

| Tool | Type | Use case |
|---|---|---|
| **Google PageSpeed Insights** | Field + Lab | Primary diagnostic; shows CrUX field data and Lighthouse lab scores |
| **Google Search Console CWV Report** | Field (CrUX) | Shows pass/fail by URL group; tracks improvement over time |
| **Chrome DevTools Performance** | Lab | Deep-dive trace for INP long tasks and LCP attribution |
| **Lighthouse** (CLI or browser) | Lab | Automated scoring; good for CI/CD integration |
| **a performance-testing tool** | Lab | Advanced testing: filmstrip, waterfall, multi-step, A/B |
| **a performance-testing tool** | Field + Lab | Continuous CWV monitoring; alerts on regressions |
| **CrUX Dashboard** (Looker Studio) | Field | Historical CWV trends by URL/origin |

---

## CWV and Ranking

- CWV is a **tiebreaker signal**, not a primary ranking factor. Pages with excellent content but poor CWV still rank; pages with perfect CWV but poor content do not.
- The ranking benefit kicks in primarily when competing pages are otherwise similar in quality.
- Google uses the 75th percentile of field data (CrUX) for ranking evaluation — not lab scores. A page can pass Lighthouse and fail CrUX if real-world conditions differ from lab.
- Mobile CWV scores are what count (mobile-first indexing).

---

## Quick CWV Improvement Checklist

- [ ] Images: WebP/AVIF format, compressed, correct dimensions, `width`/`height` set
- [ ] LCP element: not lazy-loaded; preloaded if above fold
- [ ] Critical CSS: inlined or preloaded; non-critical CSS deferred
- [ ] JavaScript: deferred or async where possible; no long tasks on interaction paths
- [ ] Fonts: preloaded; `font-display` set; no layout shift from font swap
- [ ] Third-party scripts: loaded asynchronously; deferred where possible
- [ ] Ads/iframes/embeds: reserved space with CSS
- [ ] TTFB: under 800ms; CDN in place for static assets
- [ ] Server-side rendering (SSR) or static generation for JS-heavy pages
- [ ] DOM size: under 1,400 nodes on complex pages
