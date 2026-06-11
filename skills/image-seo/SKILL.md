---
name: image-seo
description: >-
  Optimize images for organic search — alt text, file naming, image formats (WebP/AVIF),
  compression, responsive images, image sitemaps, image schema, Google Images ranking,
  and visual search. Works for any site type and any CMS. Use when the request is to
  improve image SEO, write alt text, optimize images for search, reduce image file size,
  implement responsive images, set up an image sitemap, rank in Google Images, or fix
  image-related Core Web Vitals issues. Trigger on: "image SEO", "alt text", "image
  optimization", "Google Images", "image file size", "WebP images", "responsive images",
  "image sitemap", "visual search", or "optimize images for rankings".
  Pairs with `core-web-vitals`, `on-page-optimization`, and `mobile-seo`.
metadata:
  version: 0.1.0
---

# Image SEO

This skill optimizes images for **search engine discoverability, page performance, and
accessibility** — covering alt text, file names, formats, compression, responsive
delivery, sitemaps, and schema. Images are a meaningful organic-discovery surface in
their own right (Google Images and visual search), and optimizing them improves both
image-search visibility and the LCP component of Core Web Vitals.

## When to use this skill

- Writing or auditing alt text across a site's images.
- Converting images to modern formats (WebP/AVIF) for performance.
- Setting up an image sitemap for a site with significant visual content.
- Preparing product images for ecommerce search visibility.
- Fixing LCP failures caused by unoptimized images.
- Preparing content with unique original photography or graphics for visual search.

## Before you start

Inventory the images on priority pages and capture current alt text, file names,
formats, and dimensions. Identify the LCP image on each key template — it follows
different rules (never lazy-load it) from below-the-fold images.

## Alt text

Alt text is the most important image SEO signal. It serves three purposes:
1. Describes the image to search engine crawlers.
2. Provides accessibility for screen reader users.
3. Displays as fallback text when images fail to load.

**Writing effective alt text:**

| Element | Guidance |
|---|---|
| **Length** | 80–140 characters. Enough detail to be useful; not keyword-stuffed. |
| **Content** | Describe what is depicted in the image, not what the page is about. |
| **Keyword** | Include the page's primary keyword naturally if it genuinely describes the image. |
| **Context** | Describe the function as well as the appearance for functional images (buttons, icons). |
| **Decorative images** | Use empty alt="" (alt with no value). Screen readers skip these. |
| **Avoid** | Starting with "Image of..." or "Photo of..." — this is redundant. Keyword stuffing ("blue shoes women's shoes running shoes Nike shoes"). |

**Alt text examples:**

- Weak: `alt="shoes"` or `alt=""` (for a content image)
- Over-optimized: `alt="blue running shoes buy women's running shoes Nike cheap"`
- Strong: `alt="Women's blue Nike Pegasus running shoes, side view"`

For ecommerce: include brand, product name, color, and key attribute in the alt text.

**Decorative images:** Pure visual embellishments (dividers, abstract backgrounds,
pattern fills) should have `alt=""`. Screen readers skip empty alt attributes; alt text
describing a decorative element is a noise distraction for screen reader users.

## File naming

File names are a ranking signal for Google Images. They appear in the image URL, in
image sitemaps, and as anchor text when shared.

**Rules:**
- Descriptive, hyphen-separated words: `blue-running-shoes-nike-side-view.webp`
- Lowercase: avoid mixed case.
- No generic names: `IMG_0938.jpg`, `photo1.png`, `screenshot.png` provide zero signal.
- Include the primary keyword for the image's topic where accurate.
- Keep it concise: 3–5 meaningful words.

Rename images before uploading; changing file names after upload requires URL redirects
to preserve any direct links to the original image URL.

## Image formats

| Format | Best for | Browser support | File size vs. JPEG |
|---|---|---|---|
| **WebP** | Photos, complex images (replaces JPEG/PNG for most uses) | Universal (all modern browsers) | ~25–35% smaller than JPEG |
| **AVIF** | Photos requiring maximum compression (Netflix, Netflix-scale sites) | All modern browsers | ~50% smaller than JPEG |
| **SVG** | Logos, icons, diagrams (vector, infinitely scalable) | Universal | Tiny for simple vectors |
| **PNG** | Screenshots, images requiring lossless quality or transparency | Universal | Larger than WebP for same quality |
| **JPEG** | Legacy fallback for older browsers | Universal | Baseline |

**Implementation — serve WebP with JPEG fallback:**
```html
<picture>
  <source type="image/avif" srcset="image.avif">
  <source type="image/webp" srcset="image.webp">
  <img src="image.jpg" alt="Descriptive alt text" width="800" height="450">
</picture>
```

The `<picture>` element serves the best format the browser supports with automatic
fallback.

## Compression

Even in WebP/AVIF format, images need to be compressed:
- **Lossy compression** (photos): Quality 75–85% in WebP maintains acceptable visual
  quality while minimizing file size.
- **Lossless compression** (screenshots, diagrams): Use WebP lossless or a lossless PNG optimizer.
- **Target:** Under 100KB for most images; under 300KB for hero images.

**Tools:** a web or desktop image compressor for one-off work, a cloud image-optimization
service (resize/convert/serve on the fly), an image-processing library for batch jobs, or
a WordPress image-optimization plugin. See the tools reference for specific options.

## Responsive images

Serve the correctly sized image for each device using `srcset` and `sizes`:

```html
<img
  src="hero-800w.webp"
  srcset="hero-400w.webp 400w,
          hero-800w.webp 800w,
          hero-1200w.webp 1200w,
          hero-1600w.webp 1600w"
  sizes="(max-width: 600px) 100vw,
         (max-width: 1000px) 80vw,
         1200px"
  alt="Descriptive alt text"
  width="1200"
  height="630"
  loading="lazy"
>
```

**Width and height attributes:** Always include `width` and `height`. These allow the
browser to reserve space before the image loads, preventing CLS (Cumulative Layout Shift).

**Lazy loading:** Add `loading="lazy"` to below-the-fold images. **Never** add
`loading="lazy"` to LCP images (above-fold hero images) — it delays the LCP metric.

## Image sitemaps

For sites where images are a significant traffic source (photographers, news, ecommerce,
recipe sites), an image sitemap accelerates image indexation.

**Image sitemap format (extend XML sitemap):**
```xml
<url>
  <loc>https://www.example.com/blog/how-to-bake-sourdough/</loc>
  <image:image>
    <image:loc>https://www.example.com/images/sourdough-bread.webp</image:loc>
    <image:title>Sourdough bread fresh from the oven</image:title>
    <image:caption>A golden sourdough loaf with a scored crust</image:caption>
  </image:image>
</url>
```

Submit the sitemap via Google Search Console Sitemaps.

## ImageObject schema

For images that are primary content on a page (photography portfolios, press images,
product images), add `ImageObject` schema:

```json
{
  "@context": "https://schema.org",
  "@type": "ImageObject",
  "contentUrl": "https://www.example.com/images/product-shot.webp",
  "description": "Blue running shoes on white background",
  "name": "Nike Pegasus Blue Running Shoes",
  "width": "800",
  "height": "600",
  "author": {
    "@type": "Person",
    "name": "John Doe"
  },
  "license": "https://creativecommons.org/licenses/by/4.0/"
}
```

## Google Images ranking factors

Images rank better in Google Images when:
- Alt text accurately describes the image content.
- File name is descriptive.
- The surrounding page text is topically relevant to the image.
- The page itself ranks well (domain authority passes to images on the page).
- The image is unique and original (not stock photography used across thousands of sites).
- The image is high quality (not pixelated or heavily compressed).
- The page has structured data linking the image to the content type.

**Stock images** rarely rank in Google Images for competitive queries because the same
image appears across hundreds of sites. Original photography and graphics have a
significant ranking advantage.

## Output format

For an image SEO audit:

1. **Alt text audit** — table of images missing alt text or with generic alt text; rewritten
   alt text for each.
2. **Format and compression assessment** — current formats in use; recommended conversions;
   estimated file size reduction.
3. **LCP image check** — is the LCP element an unoptimized image? Specific fix.
4. **Responsive image implementation** — which images need `srcset` and `sizes`.
5. **Image sitemap recommendation** — whether to implement and what to include.
6. **File naming audit** — images with generic names; rename recommendations.

## Common pitfalls

- **Keyword-stuffing alt text** instead of describing the image; alt is for accessibility and context, not a keyword dump.
- **Writing alt text for purely decorative images** instead of using empty `alt=""`, creating noise for screen-reader users.
- **Shipping oversized originals and letting the browser scale them,** tanking LCP on mobile.
- **Generic file names (IMG_0042.jpg)** that discard a free Google Images relevance signal.
- **Lazy-loading the hero/LCP image,** delaying the page's largest paint.

## Related Skills

- **core-web-vitals** — LCP optimization through image improvements.
- **mobile-seo** — responsive images for mobile performance.
- **on-page-optimization** — alt text as part of on-page signals.
- **technical-seo-audit** — image-related technical issues.
- **ecommerce-seo** — product image optimization for shopping results.
