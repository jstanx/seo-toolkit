# Google Ranking Factors Reference

A working reference for the major ranking signal categories. This is a practical guide, not an exhaustive list — Google uses hundreds of signals. Weights are relative estimates synthesized from common industry understanding, not official disclosures.

**Important:** Avoid framing any single signal as a "silver bullet." Ranking is holistic — a strong signal in one dimension cannot fully compensate for a serious weakness in another.

---

## Tier 1 — Foundational (must be solid before anything else matters)

| Signal | What it is | How to influence it |
|---|---|---|
| **Content relevance & intent match** | Does the page address the query's search intent (informational, commercial, transactional, navigational)? | Match content type (article, product page, comparison) to the dominant SERP format for the target query. |
| **Crawlability & indexability** | Can Googlebot access and index the page? | Clean robots.txt, no accidental noindex, no JavaScript rendering blocks, working internal links. |
| **HTTPS** | Secure connection. | SSL certificate, no mixed-content warnings. |
| **Mobile-first experience** | Is the page usable on mobile? Google uses the mobile version to rank. | Responsive design, parity of content between mobile and desktop, no intrusive interstitials. |

---

## Tier 2 — High-impact (primary differentiators among indexed pages)

| Signal | What it is | How to influence it |
|---|---|---|
| **Backlink quality & relevance** | Links from authoritative, topically relevant pages. Quantity matters less than quality. | Digital PR, link outreach, content that earns links naturally (original data, tools, definitive guides). |
| **E-E-A-T** | Experience, Expertise, Authoritativeness, Trustworthiness. Assessed site-wide and page-level. | Author bios with credentials, first-person experience, third-party mentions, accurate information, trust signals. |
| **Content depth & originality** | Covers the topic comprehensively; adds something not available elsewhere (original research, unique perspective, firsthand data). | Information gain over existing results; avoid summarizing what already ranks. |
| **Core Web Vitals** | LCP (< 2.5s), INP (< 200ms), CLS (< 0.1). A confirmed ranking signal since 2021. | Image optimization, JS minification, layout stability fixes, CDN, server response time. |
| **Topical authority** | Site recognized as a comprehensive, reliable source on a subject area. | Topic cluster architecture; consistent, deep coverage of the topic domain over time. |
| **User signals (CTR, engagement)** | Behavioral signals from Search (click-through rate, long clicks vs. pogo-sticking). | Compelling title tags and meta descriptions; content that satisfies intent fully. |

---

## Tier 3 — Important (accelerate or protect rankings)

| Signal | What it is | How to influence it |
|---|---|---|
| **On-page optimization** | Title tag, H1, URL, keyword placement, semantic coverage. | Primary keyword in title/H1/URL; related entities and LSI terms throughout body. |
| **Internal linking** | PageRank flow, topic relationships, crawl efficiency. | Contextual links from high-authority pages to new/important content; consistent anchor text. |
| **Structured data / Schema** | Enables rich results; signals entity and content type. | JSON-LD for Organization, Article, FAQPage, Product, LocalBusiness as applicable. |
| **Content freshness** | Date of last substantial update relative to query time-sensitivity. | Update time-sensitive content regularly; use `dateModified` schema honestly. |
| **Brand signals** | Branded searches, brand mentions, direct traffic, social proof. | PR, community presence, consistent brand identity across the web. |
| **Site architecture** | Depth of important pages (should be within 3 clicks of homepage), logical hierarchy. | Flat architecture, clear category structure, breadcrumbs, XML sitemap. |

---

## Tier 4 — Supporting signals (contribute but rarely decisive alone)

| Signal | What it is |
|---|---|
| **Domain age & history** | Older, clean-history domains have slight advantage. New domains are not penalized — they just lack history. |
| **TLD** | .com/.org/.co carry no inherent SEO advantage; country-code TLDs (.de, .co.uk) send strong geo-targeting signals. |
| **Social signals** | Indirect — social sharing can accelerate link acquisition and brand awareness but is not a direct ranking input. |
| **Dwell time / Time on site** | Google has not confirmed this as a direct signal but it correlates with content quality. |
| **URL length & structure** | Short, descriptive, hyphen-separated URLs. Minor signal; consistency matters more than length optimization. |
| **Image optimization** | Alt text, file naming, format (WebP/AVIF), compression. Signals for Image search; minor signal for organic. |

---

## YMYL & E-E-A-T Heightened Scrutiny

For health, finance, legal, safety, and civic content, Google applies stricter quality evaluation:

- Author credentials must be clearly stated and verifiable.
- Medical/legal/financial claims require sourcing or expert attribution.
- Trust indicators (about page, contact info, editorial policy, corrections policy) are more important.
- Thin or generic content in these categories is disproportionately penalized.

---

## What Doesn't Work (Confirmed or Strongly Indicated)

- **Keyword stuffing** — Penalized. Use keywords naturally and cover related entities.
- **Link schemes / purchased links** — Manual penalty risk + algorithmic devaluation.
- **Duplicate content at scale** — Dilutes signals; scraped or auto-generated content can trigger quality demotion.
- **Cloaking / hidden content** — Manual action risk.
- **AI-generated content without editorial review** — Not penalized as a format but penalized if unhelpful, inaccurate, or lacking E-E-A-T signals.
- **Over-disavowing** — Removing links that aren't harmful strips legitimate equity.

---

## Key Sources

- Google Search Essentials (formerly Webmaster Guidelines): developers.google.com/search/docs/essentials
- Google's Search Quality Evaluator Guidelines: available publicly, updated periodically
- an industry resource's Google Ranking Factors study
- a citation management tool Search Ranking Factors (annual)
- a backlink/keyword tool Ranking Factors study
