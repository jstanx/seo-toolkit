---
name: product-page-seo
description: >-
  Optimize individual ecommerce product pages for organic search — product titles,
  descriptions, schema markup (Product, Offer, AggregateRating), image optimization,
  review content, UGC signals, and rich result eligibility. Works for any ecommerce
  platform. Use when the request is to optimize product pages, write product descriptions
  for SEO, implement product schema, get star ratings in search results, optimize
  product images for search, improve product page rankings, or get products to appear
  in Google Shopping organic results. Trigger on: "product page SEO", "product
  description SEO", "product schema", "star ratings in search", "product rich results",
  "optimize product listings", "product title SEO", "Google Shopping organic",
  "product page optimization", or "ecommerce product rankings".
  Pairs with `ecommerce-seo`, `schema-markup`, and `image-seo`.
metadata:
  version: 0.1.0
---

# Product Page SEO

This skill optimizes **individual ecommerce product pages** for organic search — covering
the on-page content, structured data, and technical elements that determine whether a
product page earns rankings, rich results, and clicks in organic search. Product pages
are the highest-intent traffic destination on any ecommerce site; well-optimized product
pages rank for long-tail purchase-intent queries and drive direct revenue.

## When to use this skill

- Writing or auditing product descriptions for SEO.
- Implementing Product + Offer schema to unlock rich results.
- Diagnosing why product pages are not ranking despite being indexed.
- Setting up a scalable product page template with SEO requirements built in.
- Optimizing a priority set of products (best-sellers, high-margin, new launches).

## Before you start

Prioritize products by revenue and traffic potential — you won't hand-optimize
10,000 SKUs, so start where it pays. Confirm the platform's templating so changes apply
at the template level, and that Product/Offer schema renders in the server HTML, not only
client-side.

## Product page URL structure

- Descriptive slug: `/products/[product-name]/` or `/[category]/[product-name]/`
- Lowercase, hyphen-separated, no spaces
- Include the primary keyword (product name + key attribute): `/mens-blue-running-shoes-nike-pegasus-40/`
- Stable: once a product page URL is set, do not change it. If a product is discontinued
  and the URL must be removed, 301 redirect to the most relevant category page.

## Title tag optimization

Product page title tags have a distinct optimization pattern from content pages:

**Formula:** `[Brand] [Product Name] [Key Attribute] | [Store Name]`

Examples:
- `Nike Pegasus 40 Men's Running Shoe — Wide Width | SportStore`
- `iPhone 15 Pro Max 256GB Case — Clear MagSafe Compatible | CaseShop`

**Rules:**
- Lead with brand + product name (how shoppers search)
- Include the most critical differentiating attribute (size/color/material/capacity)
- Keep under 60 characters to avoid truncation
- Do not include price in the title tag (prices change; titles are cached by crawlers)

## Meta description

- 150–160 characters
- Include: brand, product name, key benefit or differentiator, and a CTA
- Mention price range or shipping offer if competitive ("Free shipping over $50")
- Write a unique meta description for every product; avoid auto-generated templates
  that produce identical descriptions across the catalog

## H1

The H1 on a product page should be the **product name** — exactly as it appears on the
page and as shoppers would search for it. Do not add store name or category to the H1.

**Example:** `Nike Pegasus 40 Men's Running Shoes — Wide Width, Blue`

## Product description SEO

The product description is the primary on-page content signal for product page rankings.

**Unique description requirements:**
- Write unique descriptions for every product. Manufacturer-supplied copy creates
  site-wide duplicate content.
- Minimum 150–300 words for standard products; 300–600 words for complex/technical products.
- Naturally incorporate the primary keyword (product name + key terms) within the
  first 100 words.
- Use the language customers use: include common synonyms, alternative names, and the
  vocabulary used in user reviews for the product.

**Description structure:**
1. **Hook** (1–2 sentences): Lead with the key benefit or use case.
2. **Features** (bullet list): 5–8 key features with brief explanations. Use `<ul>`/`<li>` —
   lists are semantically clear to both crawlers and shoppers.
3. **Details** (paragraphs): Expand on key differentiators, materials, compatibility,
   or technical specifications that shopper questions indicate matter.
4. **Specifications table:** Size, weight, dimensions, material, compatibility,
   warranty — in a clean HTML `<table>`.

**Keyword integration:** Include the target keyword naturally in:
- First sentence of the description
- At least one bullet point
- At least once in the specifications area
- Image alt text

## User-generated content as SEO asset

Customer reviews on the product page are strong SEO signals:
- Reviews add unique, keyword-rich content to each product page.
- Review text contains the natural language customers use (long-tail query match).
- Review volume correlates with ranking improvements.
- Reviews provide the social proof that improves conversion rate.

**Review implementation:**
- Load reviews as HTML on the page (not only via JavaScript — ensure they render in
  the HTML source).
- Include review count, average rating, and individual review text in the rendered HTML.
- Mark up aggregate ratings with `AggregateRating` schema.

**Review generation:** Follow up with every purchaser with a post-purchase email
sequence requesting a product review. The optimal timing is 5–10 days after confirmed
delivery (when the customer has used the product).

## Product page structured data

Product schema unlocks Google's product rich results — displaying price, availability,
and star ratings in standard organic results. This is the most impactful schema
implementation for ecommerce.

**Complete Product + Offer schema:**

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Nike Pegasus 40 Men's Running Shoes",
  "image": [
    "https://example.com/photos/pegasus40-blue-front.webp",
    "https://example.com/photos/pegasus40-blue-side.webp"
  ],
  "description": "The Nike Pegasus 40 delivers responsive cushioning for everyday training runs.",
  "sku": "NK-PEG40-M-BL-10",
  "mpn": "DV3853-400",
  "brand": {
    "@type": "Brand",
    "name": "Nike"
  },
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "4.7",
    "reviewCount": "1243"
  },
  "offers": {
    "@type": "Offer",
    "url": "https://example.com/products/nike-pegasus-40-mens/",
    "priceCurrency": "USD",
    "price": "130.00",
    "priceValidUntil": "2026-12-31",
    "itemCondition": "https://schema.org/NewCondition",
    "availability": "https://schema.org/InStock",
    "shippingDetails": {
      "@type": "OfferShippingDetails",
      "shippingRate": {
        "@type": "MonetaryAmount",
        "value": "0",
        "currency": "USD"
      },
      "deliveryTime": {
        "@type": "ShippingDeliveryTime",
        "handlingTime": {
          "@type": "QuantitativeValue",
          "minValue": 0,
          "maxValue": 1,
          "unitCode": "DAY"
        },
        "transitTime": {
          "@type": "QuantitativeValue",
          "minValue": 1,
          "maxValue": 5,
          "unitCode": "DAY"
        }
      }
    },
    "hasMerchantReturnPolicy": {
      "@type": "MerchantReturnPolicy",
      "applicableCountry": "US",
      "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
      "merchantReturnDays": 30,
      "returnMethod": "https://schema.org/ReturnByMail"
    }
  }
}
```

**Required for rich results:** `name`, `image`, `offers` (with `price`, `priceCurrency`,
`availability`). All other properties improve the richness of results.

**Out-of-stock products:** Keep the product page live with `availability: OutOfStock`
and maintain the URL. 404-ing out-of-stock products destroys any accumulated ranking
equity. If permanently discontinued, 301 redirect to the best match.

## Image optimization for product pages

- Minimum 3 images per product (front, back, lifestyle/in-use).
- All images: WebP format, descriptive filenames, unique alt text per image.
- Alt text pattern: `[Brand] [Product Name] [attribute/angle]` — "Nike Pegasus 40 Men's Running Shoe blue side view"
- At least one image ≥ 1200px × 900px (Google requires minimum 50×50px for product
  rich results but larger images perform better).
- Include images in the `image` array in Product schema.

## Breadcrumbs

Every product page must have breadcrumbs with BreadcrumbList schema:

```
Home > Category > Subcategory > Product Name
```

Breadcrumbs appear in Google SERPs for product pages when BreadcrumbList schema is
present — replacing the raw URL with a clean category path that increases CTR.

## Product page internal linking

- Link from the product page to: parent category, related products, complementary products.
- The "related products" and "customers also bought" sections should render as HTML
  anchor links with descriptive anchor text — not just product images.
- Link from blog content to relevant products where there is a natural editorial fit.

## Output format

1. **Title tag and meta description** — optimized for each priority product.
2. **Product description** — unique, keyword-integrated description for each priority
   product.
3. **Product + Offer schema** — complete JSON-LD for the product.
4. **Image alt text** — for all product images.
5. **Product page audit checklist** — checklist of all SEO requirements with pass/fail
   per product.
6. **Review generation email** — post-purchase review request email template.

## Common pitfalls

- **Duplicate content from variant URLs** (color/size) with no canonical strategy.
- **Product/Offer schema that doesn't match the visible price or availability,** which Google flags and can penalize.
- **Thin product pages** — name, price, and a stock description — with no unique copy, reviews, or specs.
- **404-ing a sold-out item** instead of keeping it live with `availability: OutOfStock` or redirecting it.
- **Skipping review markup and UGC,** forfeiting both the star-rating rich result and the unique content reviews add.

## Related Skills

- **ecommerce-seo** — overall ecommerce strategy and architecture.
- **faceted-navigation** — handling product variants and filter URLs.
- **schema-markup** — broader schema implementation context.
- **image-seo** — detailed image optimization for product images.
- **on-page-optimization** — general on-page principles applied to product pages.
- **content-briefs** — use for writing product description briefs at scale.
