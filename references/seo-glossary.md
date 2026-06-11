# SEO Glossary

Core terms used across the SEO Toolkit skills. Definitions are intentionally concise — enough to anchor usage, not a textbook.

---

## A

**Algorithm update** — A change to Google's (or another engine's) ranking systems. Core updates re-score content broadly; targeted updates address specific signals (spam, helpful content, links). Recovery typically requires addressing the underlying quality gap.

**Alt text** — HTML attribute on `<img>` tags that describes an image for screen readers and search crawlers. A primary signal for image search; 80–140 characters is the practical target.

**Anchor text** — The visible, clickable text of a hyperlink. Signals the topic of the linked page. Ideal distribution: ~40–50% branded, ~25–30% generic/URL, ≤10% exact-match keyword.

**Authority (Domain / Page)** — A composite measure of link equity and trust flowing to a domain or URL. a backlink tool calls this DR/UR; a backlink tool uses DA/PA; a backlink/keyword tool uses AS. All are third-party estimates, not Google metrics.

---

## B

**Backlink** — A link from an external domain pointing to your site. A positive ranking signal when from relevant, authoritative pages.

**Bounce rate** — Percentage of sessions where a user visits one page and leaves without further interaction. High bounce on informational content is normal; high bounce on commercial pages often signals a UX or intent mismatch.

**Breadcrumb** — A secondary navigation path showing a page's hierarchy (e.g., Home > Category > Page). Implemented via BreadcrumbList schema for rich results.

---

## C

**Canonical tag** — `<link rel="canonical" href="...">` tells search engines which URL is the preferred version when near-duplicate pages exist. Prevents duplicate-content dilution.

**Click-through rate (CTR)** — Clicks ÷ impressions in search results. A behavioral signal that, when unusually low for a position, often indicates a title/meta description mismatch with user intent.

**CLS (Cumulative Layout Shift)** — Core Web Vital measuring visual stability. Target: < 0.1.

**Crawl budget** — The number of URLs Googlebot will crawl on a site within a given period. Matters primarily for large sites (10,000+ URLs) or sites with high URL proliferation (faceted navigation, infinite scroll, parameterized URLs).

**Core Web Vitals (CWV)** — Google's user-experience metrics used as a ranking signal: LCP (loading), INP (interactivity), CLS (visual stability).

---

## D

**Disavow** — A Google Search Console tool allowing site owners to ask Google to ignore specific backlinks. Use only for demonstrably manipulative or harmful links; over-disavowing damages rankings.

**Domain Rating (DR)** — a backlink tool's metric for the strength of a domain's backlink profile on a 0–100 logarithmic scale.

**Duplicate content** — Substantially identical content appearing on two or more URLs, which splits ranking signals and confuses crawlers. Addressed via canonical tags, 301 redirects, or robots exclusion.

---

## E

**E-E-A-T** — Experience, Expertise, Authoritativeness, Trustworthiness. Google's quality framework for evaluating content. Trust is the most critical dimension. E-E-A-T is evaluated by human Quality Raters and informs algorithm training; it is not a direct ranking metric.

**Entity** — A distinct, identifiable concept (person, place, organization, product) that search engines represent in their Knowledge Graph. Entity recognition underpins semantic search.

---

## F

**Faceted navigation** — Filter/sort UI common in ecommerce (size, color, price) that generates parameter-based URLs. Primary source of crawl budget waste; managed via canonical tags, robots.txt, and URL parameter configuration.

**Featured snippet** — A selected organic result shown above the standard listings, pulled from the top-ranking pages to directly answer a query. Also feeds Google AI Overviews. Winning position zero requires clear, 40–60 word direct answers.

**Fresh content** — Content that has been recently published or substantively updated. A ranking factor for time-sensitive queries; less important for evergreen topics.

---

## G

**Google Business Profile (GBP)** — Google's free business listing, formerly Google My Business. The single most important asset in local SEO; accounts for ~30% of local pack ranking signals.

**Google Discover** — A personalized feed in the Google app and Chrome mobile that surfaces content based on user interests, not active search queries. Reaches users before they search.

**Google Search Console (GSC)** — Google's free tool giving site owners data on indexation, crawl errors, search queries, Core Web Vitals, manual actions, and enhancements. The closest thing to a direct line into Google's view of your site.

---

## H

**Hreflang** — An HTML attribute (`<link rel="alternate" hreflang="...">`) that signals to search engines which language/region version of a page to serve to which audience. Required for multilingual and multiregional sites.

**Helpful Content** — Google's informal name for the signals that reward content created primarily for humans rather than search engines. Evaluated site-wide, not just page-by-page.

---

## I

**Impression** — A count of how many times a URL appeared in search results (whether or not the user clicked). Reported in Google Search Console.

**Index** — The database of pages search engines have crawled and stored for retrieval. A page must be indexed to rank. Indexation is separate from crawling — a page can be crawled but not indexed.

**INP (Interaction to Next Paint)** — Core Web Vital measuring responsiveness to user interactions (replaced FID in 2024). Target: < 200ms.

**Internal link** — A link from one page to another within the same domain. Distributes PageRank, signals content relationships, and guides crawlers.

---

## J

**JavaScript SEO** — Practices ensuring that pages relying on client-side JavaScript are fully crawlable and indexable. Google can render JavaScript but with delay; server-side rendering (SSR) eliminates the risk.

---

## K

**Keyword** — A word or phrase users type into a search engine. In modern SEO, the unit of work is search intent, not the literal keyword.

**Keyword cannibalization** — When multiple pages on the same domain compete for the same keyword/intent, diluting each other's ranking potential. Resolved by consolidating or differentiating pages.

**Knowledge Graph** — Google's structured database of entities and their relationships, used to power Knowledge Panels, AI Overviews, and semantic search. Getting your brand represented in the Knowledge Graph is a high-leverage SEO goal.

---

## L

**LCP (Largest Contentful Paint)** — Core Web Vital measuring perceived load speed. Target: < 2.5 seconds.

**Link equity (PageRank)** — The ranking value passed between pages via hyperlinks. Flows from external sites to your pages, and from page to page via internal links.

**Local pack** — The block of three business listings (the "3-pack") Google shows above organic results for location-intent queries. Driven by Google Business Profile, relevance, proximity, and prominence.

**Log file** — A raw server access log recording every HTTP request, including Googlebot crawls. Log file analysis is the most accurate way to understand what crawlers actually do on your site.

**Long-tail keyword** — A specific, longer phrase (typically 3+ words) with lower volume but higher intent and lower competition than head terms. Forms the majority of actual search queries.

---

## M

**Meta description** — The HTML snippet shown below the title in search results. Not a direct ranking factor, but strong copy lifts CTR. Optimal length: 150–160 characters.

**Mobile-first indexing** — Google uses the mobile version of a page as the primary basis for indexing and ranking.

---

## N

**NAP** — Name, Address, Phone. The core citation data for local businesses. Consistency across all directories is a foundational local SEO requirement.

**Noindex** — A robots meta tag or HTTP header directing search engines not to include a page in their index. Use for thin, duplicate, or private pages.

---

## O

**Organic search** — Non-paid search traffic from search engine results pages. Distinguished from paid search (PPC/SEM).

**Off-page SEO** — Ranking signals that come from outside your own website: backlinks, brand mentions, reviews, social signals.

**On-page SEO** — Optimizations applied directly to a webpage: title tags, headings, content, URL, internal links, schema markup.

---

## P

**PageRank** — Google's original algorithm for measuring the importance of a page based on the quantity and quality of links pointing to it. Still a core signal, now one of many.

**Pillar page** — A comprehensive, long-form page (typically 3,000–5,000 words) covering a broad topic, linked to and from a cluster of more specific supporting pages. The center of a topic cluster content strategy.

**Programmatic SEO** — Using templates and structured data to generate hundreds or thousands of optimized pages at scale. Common for comparison pages, location pages, and integration directories.

---

## R

**Redirect (301 / 302)** — 301 = permanent move (passes ~99% of link equity). 302 = temporary move (passes less equity, use sparingly). Redirect chains (A→B→C) waste crawl budget; keep chains to one hop.

**Rich result** — An enhanced search listing with extra visual elements (star ratings, images, price, FAQ accordions) enabled by structured data/schema markup. Improves CTR by an average of 30–35%.

**Robots.txt** — A text file at the root of a domain instructing crawlers which URLs they may or may not access. Does not prevent indexation of blocked URLs; use noindex for that.

---

## S

**Schema markup** — Structured data in JSON-LD (preferred), Microdata, or RDFa format that helps search engines understand page content and entities. Enables rich results and Knowledge Graph signals.

**Search intent** — The underlying goal of a search query: informational (learn), navigational (find a specific site), commercial investigation (research options), or transactional (buy/act). Matching content type to intent is more important than keyword density.

**SERP** — Search Engine Results Page. The page of results a search engine returns for a query, including organic listings, paid ads, featured snippets, local packs, images, videos, and AI Overviews.

**Sitemap (XML)** — A file listing URLs on your site to help search engines discover and crawl content. Submit via Google Search Console. Required for large, deeply nested, or frequently updated sites.

**Site migration** — Moving a website to a new domain, URL structure, or CMS. High-risk SEO event requiring a comprehensive redirect plan, pre- and post-launch crawl audits, and close monitoring.

---

## T

**Title tag** — The HTML `<title>` element shown as the blue link in search results. One of the strongest on-page ranking signals. Optimal length: 50–60 characters; front-load the primary keyword.

**Topical authority** — The degree to which a site is recognized as a comprehensive, reliable source on a subject. Built through complete topic cluster coverage, E-E-A-T signals, and consistent publishing depth.

**Topic cluster** — A content architecture where one pillar page covers a broad topic at high level, linked bidirectionally to multiple supporting cluster pages that cover subtopics in depth.

**Trust** — The T in E-E-A-T. The most critical dimension; encompasses accuracy, transparency, secure site indicators (HTTPS), contact information, editorial standards, and third-party corroboration.

---

## U

**URL structure** — The format and hierarchy of page addresses. SEO-friendly URLs are short, descriptive, hyphen-separated, lowercase, and mirror site architecture.

---

## W

**WebP / AVIF** — Modern image formats. WebP offers ~25–35% smaller files than JPEG at equivalent quality. AVIF offers ~50% smaller. Both supported across modern browsers; serve via `<picture>` element with JPEG fallback.

---

## Y

**YMYL (Your Money or Your Life)** — Google's classification for content that could significantly affect health, financial stability, safety, or societal welfare. Subject to heightened E-E-A-T scrutiny.
