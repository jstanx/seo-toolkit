---
name: video-seo
description: >-
  Optimize video content for search visibility — YouTube SEO, video schema markup,
  video embedding SEO, Google video search optimization, video chapter timestamps,
  video sitemaps, thumbnail optimization, transcript SEO, and video content strategy.
  Works for YouTube channels, site-embedded video, and video-heavy content programs.
  Use when the request is to improve YouTube rankings, rank videos in Google search,
  implement video schema, optimize video thumbnails, add video chapters, create a video
  SEO strategy, submit a video sitemap, or maximize video search visibility. Trigger
  on: "video SEO", "YouTube SEO", "rank videos in Google", "video schema", "VideoObject
  schema", "video sitemap", "video chapters", "YouTube optimization", "video thumbnail
  SEO", or "video search visibility".
  Pairs with `schema-markup`, `content-strategy`, and `featured-snippet-optimization`.
metadata:
  version: 0.1.0
---

# Video SEO

This skill optimizes **video content for search visibility** across both YouTube (a major
search surface in its own right) and Google's video results. Google shows video carousels
for how-to, tutorial, product-review, and entertainment queries, and YouTube-ranked videos
also surface in standard Google SERPs — so video is a second front for organic visibility.

## When to use this skill

- The business produces video content that is not ranking in YouTube or Google search.
- Setting up a YouTube channel SEO strategy from scratch.
- Embedding videos on a site and wanting them to rank in Google Video results.
- Implementing VideoObject schema to enable video rich results in Google.
- Improving CTR on video content through thumbnail and title optimization.
- Building a video content strategy that serves both SEO and audience growth.

## Before you start

Decide where the video must rank — YouTube search, Google video results, or both —
because the tactics differ. For on-site video, confirm VideoObject schema and supporting
on-page text; for YouTube, you're optimizing the title, description, chapters, and
thumbnail.

## YouTube SEO

YouTube's search algorithm ranks videos based on relevance, engagement, and satisfaction.
Unlike Google, YouTube can measure direct watch behavior — watch time, click-through rate,
and engagement (likes, comments, shares) are all ranking signals.

### Video title optimization

The YouTube video title is the primary keyword targeting signal.

**Rules:**
- Place the primary keyword as early in the title as possible
- Target one primary keyword per video — not 5
- Keep under 60 characters to avoid truncation in search results
- Accurate to the video content — misleading titles increase bounce and reduce watch time
- Natural language > keyword-stuffed fragments: "How to Make Cold Brew Coffee at Home"
  vs. "cold brew coffee home cold brew recipe coffee cold brew"
- Include compelling modifiers that improve CTR: "in 10 Minutes", "for Beginners",
  "Without Equipment", the current year

### Video description

YouTube descriptions are crawlable and indexable — they are the body text equivalent
for video SEO.

**Optimization:**
- First 2–3 lines: the most important content (appears before "show more"). Include
  the primary keyword and a clear explanation of the video's value.
- Full description: 200–500 words minimum. Include related keywords naturally.
  Cover the topics the video addresses, with timestamps.
- Chapter timestamps (see below).
- Links: link to the relevant page on your website, related resources, and social
  profiles. YouTube descriptions with links drive referral traffic.
- Call to action: subscribe, comment, like, visit the website.

### Video chapters (timestamps)

Chapters are one of the highest-ROI YouTube SEO tactics. They:
- Break the video into navigable sections (improves UX and watch time)
- Make each chapter's title and content independently indexable by YouTube
- Enable "Key Moments" in Google Search — specific chapter previews shown in Google's
  video rich results
- Each chapter effectively functions as a sub-keyword within the video

**Format:**
```
0:00 Introduction
0:45 What is cold brew coffee?
2:10 Equipment you need
4:30 The brewing ratio
6:00 Steeping time and process
9:15 Filtering and storing
11:00 Serving suggestions
```

Add timestamps in the video description. The first timestamp must be at 0:00.

### Tags and categories

**Tags:** Less important than titles and descriptions but still contribute to context.
Add 5–10 relevant tags. Include: the primary keyword, related topics, brand name,
and common misspellings or alternate terms.

**Category:** Select the most accurate category (Education, How-to & Style, etc.).
Categories help YouTube surface the video to the right audience.

### Thumbnail optimization

Thumbnail is the primary CTR driver — it determines whether a user clicks when the
video appears in search or recommendations.

**Effective thumbnail elements:**
- Bold, readable text (3–5 words max — legible at small thumbnail sizes)
- High contrast: bright colors against dark backgrounds, or vice versa
- Human face with clear expression (fear, surprise, curiosity) increases CTR
- Close-up crops > wide shots
- Consistent visual brand identity across the channel
- No misleading imagery (YouTube penalizes clickbait thumbnails when watch time drops)

**Custom thumbnails always outperform auto-generated screenshots.** Always upload a
custom thumbnail. Ideal size: 1280×720px, JPG, under 2MB.

### YouTube channel SEO

- **Channel name:** Include the brand name. A keyword in the channel name is a minor
  signal but accuracy to brand is more important.
- **Channel description:** 1,000 characters max. Include primary topic keywords and
  a clear description of what the channel covers.
- **Channel keywords:** Set in YouTube Studio → Settings → Channel → Basic Info.
  Include 5–10 relevant keywords.
- **Playlists:** Organize videos into topic playlists. Playlists increase session
  watch time (autoplay flows through the playlist) and provide keyword context.

### YouTube engagement signals

Rankings in YouTube search are heavily influenced by engagement:
- **Watch time / Average view duration:** The most important signal. Aim for >50%
  average view duration. High drop-off in the first 30 seconds suppresses rankings.
- **Click-through rate:** How often the video is clicked when shown. Higher CTR = more
  relevant title/thumbnail for this query.
- **Likes, comments, shares:** Secondary signals. End cards with a specific comment
  prompt increase comment velocity.
- **Subscribers from video:** Users who subscribe after watching signal strong satisfaction.

## Video SEO for Google Search

### VideoObject schema

To earn video rich results in Google Search, implement VideoObject schema on the page
where the video is embedded:

```json
{
  "@context": "https://schema.org",
  "@type": "VideoObject",
  "name": "How to Make Cold Brew Coffee at Home",
  "description": "Step-by-step guide to making cold brew coffee at home without any special equipment.",
  "thumbnailUrl": "https://example.com/images/cold-brew-thumbnail.jpg",
  "uploadDate": "2026-05-15",
  "duration": "PT11M30S",
  "contentUrl": "https://www.youtube.com/watch?v=VIDEO_ID",
  "embedUrl": "https://www.youtube.com/embed/VIDEO_ID",
  "publisher": {
    "@type": "Organization",
    "name": "Coffee Guide",
    "logo": {
      "@type": "ImageObject",
      "url": "https://example.com/logo.png"
    }
  },
  "hasPart": [
    {
      "@type": "Clip",
      "name": "What is cold brew coffee?",
      "startOffset": 45,
      "endOffset": 130,
      "url": "https://www.youtube.com/watch?v=VIDEO_ID&t=45"
    },
    {
      "@type": "Clip",
      "name": "The brewing ratio",
      "startOffset": 270,
      "endOffset": 360,
      "url": "https://www.youtube.com/watch?v=VIDEO_ID&t=270"
    }
  ]
}
```

The `hasPart` array with `Clip` objects maps to the video chapter timestamps and
enables "Key Moments" in Google Search.

**Required for video rich results:** `name`, `description`, `thumbnailUrl`, `uploadDate`.
All other properties improve richness.

### Video sitemap

For sites with significant video content, submit a video sitemap to help Google discover
and index embedded videos:

```xml
<url>
  <loc>https://example.com/blog/how-to-make-cold-brew/</loc>
  <video:video>
    <video:thumbnail_loc>https://example.com/images/cold-brew-thumbnail.jpg</video:thumbnail_loc>
    <video:title>How to Make Cold Brew Coffee at Home</video:title>
    <video:description>Step-by-step guide to making cold brew coffee at home.</video:description>
    <video:content_loc>https://example.com/videos/cold-brew.mp4</video:content_loc>
    <video:player_loc>https://www.youtube.com/embed/VIDEO_ID</video:player_loc>
    <video:duration>690</video:duration>
    <video:publication_date>2026-05-15T00:00:00+00:00</video:publication_date>
  </video:video>
</url>
```

### Video embedding for SEO

When embedding YouTube videos on site pages:
- Embed videos that are relevant to the page content — relevance strengthens both
  the video's and the page's SEO signals.
- The video should be the primary content of the page or support it directly (not
  decorative).
- The surrounding page text should describe the video's content — this context helps
  Google understand the video without watching it.
- Load the video player with optimal performance: lazy-load the iframe; use
  YouTube's `loading="lazy"` attribute to avoid LCP penalties on pages where the
  video is not the above-the-fold content.

### Transcripts

Video transcripts on the page:
- Make video content accessible to users who prefer to read
- Provide indexable text that reinforces the video's topic keywords
- Enable featured snippet capture from video content
- Improve dwell time (some users read transcripts rather than watching)

Tools to generate transcripts: YouTube's auto-captions (edit for accuracy),
Otter.ai, Descript, Rev.

## Output format

1. **YouTube channel audit** — title, description, keywords, playlist structure;
   optimization recommendations.
2. **Video title and description optimization** — rewritten titles and descriptions
   for priority videos.
3. **Chapter timestamp structure** — timestamps for priority videos.
4. **VideoObject schema** — complete JSON-LD for embedded videos.
5. **Thumbnail brief** — design brief for custom thumbnails.
6. **Video sitemap** — sitemap XML for video content.
7. **Transcript integration plan** — which pages need transcripts added.

## Common pitfalls

- **Treating YouTube like Google.** YouTube ranks on watch time and engagement, not just keywords — a weak first 30 seconds sinks a video.
- **Auto-generated thumbnails** instead of custom ones, forfeiting the biggest CTR lever.
- **Embedding a video with no surrounding text or VideoObject schema,** so Google can't understand or feature it.
- **Skipping chapters/timestamps,** missing Key Moments in Google and the watch-time lift on YouTube.
- **Lazy-loading or heavy embeds** that wreck LCP when the video is above the fold.

## Related Skills

- **schema-markup** — VideoObject schema as part of broader schema implementation.
- **content-strategy** — video as a content type in the editorial calendar.
- **featured-snippet-optimization** — video snippets in SERP features.
- **core-web-vitals** — video embedding performance and LCP impact.
- **on-page-optimization** — page-level SEO for pages with embedded video.
