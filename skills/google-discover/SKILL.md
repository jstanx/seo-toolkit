---
name: google-discover
description: >-
  Optimize content for Google Discover — the personalized content feed that surfaces
  articles to mobile users based on interests without a search query. Covers Discover
  eligibility requirements, content signals (topics, freshness, engagement), image
  requirements, E-E-A-T for Discover, content velocity, topic authority for Discover,
  and Discover performance measurement in GSC. Use when the request is to get content
  into Google Discover, improve Discover impressions, optimize articles for the Google
  feed, understand why content is or isn't appearing in Discover, or build a Discover
  traffic strategy. Trigger on: "Google Discover", "Discover feed", "Google feed
  traffic", "Discover optimization", "Discover impressions", "appear in Google
  Discover", "Discover traffic strategy", or "personalized Google feed".
  Pairs with `image-seo`, `eeat-optimization`, and `content-strategy`.
metadata:
  version: 0.1.0
---

# Google Discover Optimization

This skill optimizes content for **Google Discover** — the personalized interest-based
content feed served to hundreds of millions of mobile users through the Google app and
Chrome mobile browser. Unlike search, Discover is entirely intent-free: Google pushes
content to users based on their interests and behavior, not a query they typed.

Discover is a significant traffic source for publishers, news sites, and content-heavy
brands. A single well-performing Discover article can drive 10,000–100,000+ visits
over 24–72 hours.

## When to use this skill

- A publisher or content brand wants traffic from the Google Discover feed.
- Diagnosing why content does or doesn't appear in Discover.
- Optimizing articles (images, headlines, freshness) for feed eligibility.
- Building a Discover-aware content and image strategy.

## Before you start

Confirm the baseline: a mobile-friendly site with no manual actions, and
`max-image-preview:large` set so Google can show full-size images. Open GSC's Discover
report (it appears only once you've had Discover impressions) for the current baseline.

## What Google Discover is

- A personalized content feed served to logged-in Google users on Android and iOS
- Available in the Google app, Chrome mobile new tab page, and Google.com on mobile
- Powered by the user's Search history, location, YouTube watch history, and declared
  interests
- Not a search result — users see content proactively, not in response to a query
- Updated continuously; content surfaces when Google believes it's relevant to a user's
  interests at that moment

**Discover vs. search traffic:**
| | Search | Discover |
|---|---|---|
| Triggered by | User query | Google's interest model |
| Predictability | High (consistent for ranked keywords) | Low (unpredictable spikes) |
| Duration | Long-lasting (rankings persist) | Short-lived (48–72 hour spike) |
| Volume per article | Steady | Can be massive but fades quickly |
| Targeting | Keyword-based | Interest + topic-based |

## Eligibility requirements

Before optimizing for Discover, confirm the site meets the baseline:

1. **Indexed pages on a mobile-friendly site.** Discover only surfaces content from
   mobile-friendly pages. Verify in GSC Mobile Usability report.
2. **No manual action or security issues.** Check GSC Security Issues.
3. **Content follows Google's core content policies.** Sites with repeated violations
   (misinformation, spam, dangerous content) are excluded.
4. **Publisher pages enabled in GSC.** Previously called "Discover" in GSC; some
   properties require enabling via Google Web Stories.

## Ranking signals for Google Discover

Unlike search, Discover does not use keyword matching as a primary signal. Instead:

**1. Topic alignment with user interests**
Google builds interest profiles for each user. Content that aligns with topics the user
has engaged with — through search, YouTube, news reading — is more likely to surface.

Implication: Sites with clear topical authority on a specific subject are more likely
to appear in feeds of users who have shown interest in that topic.

**2. Content quality and E-E-A-T**
Google's quality systems apply to Discover as strongly as to search. Content from sites
with strong E-E-A-T signals (authoritative authors, credible sourcing, trust signals)
is preferred. Medical, financial, and political content faces higher scrutiny.

**3. Title and headline appeal (CTR optimization)**
Discover cards show: headline, hero image, site name. The headline is the primary
CTR driver. Headlines that generate curiosity, emotion, or urgency perform best.

**Rules for Discover headlines:**
- Compelling and honest — curiosity-gap headlines that don't deliver are penalized
  (low dwell time signals poor quality)
- Avoid "clickbait" that misrepresents the content (Google's systems detect and suppress
  these over time)
- Present a specific, interesting angle — "15 Types of Coffee Explained" is weaker than
  "The Science Behind Why Cold Brew Tastes Less Bitter"
- 65–80 characters optimal (Discover card shows more text than a typical SERP title)

**4. Large, high-quality images (required)**
Discover cards are image-dominant. Pages without a large image rarely appear in Discover.

**Image requirements:**
- Minimum 1200 pixels wide (Google recommends at least 1200×630px for optimal display)
- Set `max-image-preview:large` in robots meta tag or response header:
  `<meta name="robots" content="max-image-preview:large">`
  Without this, Google can only show small thumbnails and the content is disadvantaged
  in Discover.
- Unique, visually compelling images — stock photos and generic images underperform
  original photography
- The image should directly relate to the article content
- No images blocked by robots.txt

**5. Content freshness and publishing velocity**
Discover surfaces recently published content. Sites that publish consistently give
Google a regular stream of content to evaluate for users' feeds.

**Freshness considerations:**
- Evergreen content can surface repeatedly, not just immediately after publication
- Sites with consistent publishing cadence (daily or multiple times per week) tend
  to have stronger Discover performance than infrequent publishers
- Major content updates to existing articles can re-trigger Discover appearances

**6. Engagement signals from existing content**
Google tracks how Discover users engage with content from each site — do they read it,
share it, or bounce back immediately? High engagement rates from Discover traffic
improve the site's Discover standing.

## Content types that perform well in Discover

**High Discover performance patterns:**
- **Trending news and breaking developments** — time-sensitive content on topics users
  follow
- **Evergreen interest content** — high-interest lifestyle, health, food, technology,
  entertainment that remains relevant over time
- **Opinion and perspective** — "Why X is happening" and "The real reason Y" framing
- **Visual-first content** — content built around strong hero images
- **List and summary formats** — "10 things about X" surfaces well in Discover
- **How-to content on popular topics** — especially for lifestyle, cooking, home

**Lower Discover performance patterns:**
- **B2B-only topics** — technical content for narrow professional audiences
- **Transactional content** — "buy now" pages, product listings without editorial angle
- **Thin content** — low word count, minimal narrative
- **Controversial or misleading headlines** — penalized by engagement data

## Optimizing for Discover

**Step 1: Set `max-image-preview:large`**
The single highest-impact Discover optimization for most sites. Ensure this is in the
`<head>` of every article page:
```html
<meta name="robots" content="index, follow, max-image-preview:large">
```

**Step 2: Featured image on every article**
Every article must have a large (1200px+), unique, high-quality featured image that
accurately represents the content.

**Step 3: Compelling, honest headlines**
Review existing article headlines. Rewrite headlines that are:
- Generic ("The Benefits of Cold Brew Coffee")
- Too short/vague ("Cold Brew Guide")
- Keyword-stuffed without narrative appeal

Target headlines that are specific, interesting, and honest about the article's unique angle.

**Step 4: Build topical authority on interest-aligned topics**
Identify the 3–5 topics most aligned with the target audience's interests and Google's
user interest categories. Publish consistently on these topics. Topical depth signals
to Discover that the site is a go-to source for that interest category.

**Step 5: Structured data for articles**
Implement Article schema with `datePublished` and `dateModified`. Freshness signals
in structured data reinforce Discover's recency assessment.

**Step 6: Mobile UX**
All Discover traffic is mobile. Ensure every article page:
- Passes GSC Mobile Usability test
- Has no intrusive interstitials above the content
- Loads quickly (Discover users are mobile; slow pages have high bounce rates)
- Text is readable without zooming

## Measuring Discover performance

In Google Search Console:

1. **Performance → Discover** (separate tab from "Search"): shows Clicks, Impressions,
   CTR for Discover traffic specifically.

2. **Key metrics to track:**
   - Total Discover impressions (how often content is shown to users)
   - Total Discover clicks
   - Average CTR by article (title/image quality signal)
   - Top pages by Discover traffic

3. **Month-over-month trend:** Discover traffic is volatile. Measure 30-day and
   90-day totals rather than week-over-week.

4. **GA4 segment:** Create a GA4 segment for `Session source / medium = google / discover`
   to track Discover users' behavior (bounce rate, pages per session, conversion).

**Note:** Discover performance is not fully controllable and is more volatile than
organic search. Treat it as supplementary traffic, not a primary channel. Optimize
for Discover eligibility, then focus on content quality and topical authority as the
primary levers.

## Output format

1. **Discover eligibility audit** — mobile-friendliness, `max-image-preview` status,
   image sizes across key articles, manual actions check.
2. **Headline audit** — priority articles with headline rewrite recommendations.
3. **Image audit** — articles missing large feature images or with images below 1200px.
4. **Discover performance baseline** — current clicks, impressions, and CTR from GSC.
5. **Topical authority alignment** — which topics the site has the strongest Discover
   presence on; content recommendations to strengthen those topics.
6. **Article schema audit** — whether Article schema with accurate datePublished is
   implemented across article pages.

## Common pitfalls

- **No large (1200px+) image, or missing `max-image-preview:large`,** which alone keeps most content out of Discover.
- **Clickbait headlines that under-deliver;** Discover's engagement signals demote them over time.
- **Treating Discover as a controllable, steady channel.** It is volatile and interest-driven — build for eligibility, not guarantees.
- **Stock or generic images** that suppress performance versus unique, compelling visuals.
- **Ignoring E-E-A-T and accuracy,** which Discover applies strictly (especially on YMYL topics).

## Related Skills

- **on-page-optimization** — article title optimization for both search and Discover.
- **image-seo** — image quality and sizing for Discover cards.
- **eeat-optimization** — E-E-A-T signals that support Discover placement.
- **content-strategy** — content calendar with Discover-optimized formats.
- **mobile-seo** — mobile UX requirements for Discover traffic.
- **schema-markup** — Article schema with freshness signals.
