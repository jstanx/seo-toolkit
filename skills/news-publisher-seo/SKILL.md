---
name: news-publisher-seo
description: >-
  Optimize news and publisher sites for Google News, Top Stories, and time-sensitive
  search — news eligibility, NewsArticle schema, news sitemaps, speed of indexing for
  breaking content, article freshness and updates, author authority for news, and the
  E-E-A-T bar publishers are held to. Works for news outlets, magazines, and any site
  publishing time-sensitive content. Use when the request is to get into Google News or
  Top Stories, optimize a news or publisher site, rank breaking news, set up a news
  sitemap, implement NewsArticle schema, or improve news indexing speed. Trigger on:
  "Google News", "Top Stories", "news SEO", "news sitemap", "NewsArticle schema",
  "publisher SEO", "rank breaking news", or "get into Google News".
  Pairs with `google-discover`, `schema-markup`, and `eeat-optimization`.
metadata:
  version: 0.1.0
---

# News & Publisher SEO

This skill optimizes time-sensitive content for **Google News, the Top Stories carousel,
and fast news indexing** — the surfaces where minutes matter and the rules differ from
evergreen SEO. Publishers compete on speed of indexing, freshness, source authority, and a
high E-E-A-T bar, not just on links and depth.

## When to use this skill

- A news outlet, magazine, or blog wants visibility in Google News or Top Stories.
- Breaking or trending content needs to be indexed in minutes, not hours.
- Setting up the publisher technical stack (news sitemap, NewsArticle schema).
- Diagnosing why timely content isn't appearing in news surfaces.
- Strengthening the author and source authority that news ranking depends on.

## Before you start

Confirm the site genuinely publishes timely, original journalism or time-sensitive content
— news surfaces are for that, not evergreen marketing content (which belongs in regular
search and, for feeds, `google-discover`). Read `seo-foundation.md` for the topics and
authors that define the publication.

## How news surfaces work

- **Google News** (news.google.com and the app) — a dedicated news destination; any quality
  news site can be surfaced (no manual application is required).
- **Top Stories** — the news carousel inside regular Search for newsworthy queries; the
  highest-value placement and the hardest to win.
- Both prioritize **freshness, original reporting, source authority, and clear authorship**.
  Speed of indexing is decisive — a story indexed an hour late has often missed the window.

## Technical foundation

**News sitemap** — a separate XML sitemap for content published in the **last 48 hours**:
```xml
<url>
  <loc>https://example.com/2024/story-slug/</loc>
  <news:news>
    <news:publication>
      <news:name>Example News</news:name>
      <news:language>en</news:language>
    </news:publication>
    <news:publication_date>2024-05-15T09:30:00+00:00</news:publication_date>
    <news:title>Headline of the story</news:title>
  </news:news>
</url>
```
- Include only articles from the last two days; remove older ones automatically.
- Update it the instant a story publishes — this is the primary signal for fast discovery.

**NewsArticle schema** on every article (see `schema-markup`): `headline`, `datePublished`,
`dateModified`, `author` (linked to a Person), `publisher` (Organization with logo), and
`image`. Keep `headline` accurate and within Google's length guidance.

**Speed of indexing:**
- Ping/refresh the news sitemap on publish; ensure fast server response and clean crawl paths.
- Stable, descriptive URLs set at publish (avoid changing the slug after the fact).
- For major stories, request indexing in GSC — sparingly.

## Editorial signals that win news placement

- **Original reporting.** Aggregated or rewritten wire copy rarely earns Top Stories; original
  angles, quotes, and on-the-ground reporting do.
- **Freshness and updates.** For developing stories, update the same article with a clear
  "Updated [time]" and bump `dateModified` rather than spawning many thin posts.
- **Clear authorship.** Real, named journalists with bylines and author pages (Person schema)
  — anonymous news content struggles.
- **Accurate, non-clickbait headlines.** Headlines that overpromise relative to the article
  are demoted; the `headline` in schema should match the visible headline.
- **Topical authority.** Sites with a consistent track record on a beat surface faster for it.

## E-E-A-T for publishers (a higher bar)

News is treated as high-stakes (often YMYL — politics, health, finance), so:
- Named, credentialed journalists with author pages and clear expertise on the beat.
- A visible masthead, editorial standards/ethics policy, corrections policy, and ownership
  transparency.
- Accurate sourcing — quotes, primary documents, and named sources.
- Clear separation of news, opinion, and sponsored content, each labeled.

## Diagnosing missing news visibility
- **Not in Google News at all** → check for manual policy issues, that the site publishes
  genuine timely content, and that articles are indexable (no accidental noindex) with valid
  NewsArticle schema.
- **Indexed but never in Top Stories** → usually authority/originality, not technical:
  strengthen original reporting, author authority, and beat consistency.
- **Indexed too slowly** → news sitemap not updating on publish, slow crawl, or unstable URLs.

## Output format
1. **Eligibility & technical audit** — news sitemap, NewsArticle schema, indexability, indexing speed.
2. **Editorial recommendations** — originality, freshness/update workflow, headline quality, authorship.
3. **E-E-A-T / trust gaps** — masthead, author pages, standards/corrections policies, labeling.
4. **Beat authority plan** — the topics to own and the consistency needed to surface for them.
5. **Diagnosis** — for missing visibility, which layer (policy / technical / editorial / authority) is the cause.

## Common pitfalls
- **Aggregating wire copy** and expecting Top Stories — originality is the price of entry.
- **A news sitemap that includes old articles** or doesn't update the moment a story publishes.
- **Spawning many thin posts** on a developing story instead of updating one canonical article.
- **Clickbait headlines** that don't match the article (and a schema `headline` that doesn't match the page).
- **Anonymous or low-authority bylines** on content held to a YMYL trust bar.

> Never fabricate sourcing, quotes, or timestamps to look fresher or more authoritative —
> in news, accuracy and honest datestamps are the ranking signal, and faking them is both a
> trust and a policy risk. Flag anything unverified `(assumption)`.

## Related Skills
- **google-discover** — the interest-feed surface for content (overlaps with, but distinct from, news).
- **schema-markup** — NewsArticle, Person, and Organization markup for publishers.
- **eeat-optimization** — the heightened author and trust signals news requires.
- **technical-seo-audit** — indexing speed and crawl health that fast news depends on.
- **topical-authority** — beat consistency that drives news surfacing.
