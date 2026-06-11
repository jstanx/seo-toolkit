---
name: ecommerce-seo
description: >-
  Build a comprehensive ecommerce SEO strategy — site architecture for large catalogs,
  category page optimization, faceted navigation management, internal linking at scale,
  duplicate content prevention, crawl budget optimization, and ecommerce-specific
  structured data. Covers both small shops and large enterprise catalogs. Use when the
  request is to improve ecommerce SEO, optimize an online store, fix ecommerce crawl
  issues, set up category page SEO, manage faceted navigation, handle duplicate product
  content, or build an ecommerce SEO strategy. Trigger on: "ecommerce SEO", "online
  store SEO", "category page SEO", "product catalog SEO", "faceted navigation SEO",
  "ecommerce site architecture", "Shopify SEO", "WooCommerce SEO",
  "ecommerce duplicate content", or "product page rankings".
  Pairs with `product-page-seo`, `faceted-navigation`, and `schema-markup`.
metadata:
  version: 0.1.0
---

# Ecommerce SEO

This skill builds and executes **ecommerce SEO strategy** for online stores — covering
the architectural, technical, and content challenges specific to product catalog sites.
Ecommerce SEO differs from content SEO in scale (thousands of URLs), structural
complexity (categories, filters, variants), and the unique duplicate content and
crawl budget challenges that come with large product catalogs.

## When to use this skill

- Setting up SEO for a new ecommerce store.
- Auditing and improving SEO for an existing store with poor organic visibility.
- A large catalog site (1,000+ SKUs) has crawl budget or indexation issues.
- Category pages are not ranking despite good product inventory.
- Faceted navigation is generating thousands of duplicate or thin URLs.
- The store recently migrated platforms (e.g., Magento → Shopify) and rankings dropped.
- Building out an ecommerce SEO roadmap alongside paid search.

## Before you start

Identify the platform (Shopify, WooCommerce, Magento, or custom), the catalog size,
and the top categories by revenue. Crawl the site to see how facets and parameters
generate URLs today, and read `seo-foundation.md` for the priority products and
competitive set.

## Ecommerce site architecture

Ecommerce architecture must balance user experience (browse and filter) with crawl
efficiency (not wasting Googlebot's time on low-value URLs).

**Ideal architecture depth:**

```
Homepage (/)
├── Category page (/[category]/)
│   ├── Subcategory page (/[category]/[subcategory]/)
│   │   ├── Product page (/[category]/[subcategory]/[product]/)
│   │   └── Product page
│   └── Product page (if no subcategory)
├── Brand pages (/brands/[brand]/)
└── Content / blog (/blog/[post]/)
```

**Rules:**
- Keep product pages within 3 clicks of the homepage.
- Every category and subcategory page should be discoverable via navigation, not just
  faceted filter URLs.
- Product URLs should be stable — changing URL structure requires 301 redirects.
- Avoid parameter-based navigation for main categories (`?cat=shoes` → use `/shoes/`).

## Category page SEO (highest ROI in ecommerce)

Category pages rank for broad, high-volume commercial keywords ("men's running shoes",
"kitchen appliances under $100"). They are typically the highest-traffic pages on a
well-optimized ecommerce site.

**Category page requirements:**

| Element | Guidance |
|---|---|
| **H1** | Primary keyword + category name (e.g., "Men's Running Shoes") |
| **Introductory content** | 100–300 words of unique content above the product grid. Explains the category, key buying considerations, brand selection. Not keyword-stuffed. |
| **Title tag** | Primary keyword + brand + modifier: "Men's Running Shoes — Free Shipping — Brand" |
| **Meta description** | Mention the number of products, free shipping, and brand differentiator |
| **Pagination** | Use `rel="next"` and `rel="prev"` (or consolidate via canonical — see below) |
| **Breadcrumbs** | Required — with BreadcrumbList schema |
| **Internal links** | Link to subcategories, featured products, and relevant blog content |
| **Schema** | BreadcrumbList; optionally ItemList for product listings |

**Category page content:** Content above or below the product grid is important for
ranking but must be genuinely useful to shoppers. The worst practice: generic 500-word
keyword-stuffed blocks that shoppers never read. The best practice: buying guides,
comparison criteria, size guides, brand overviews — useful shopping context.

## Faceted navigation SEO

Faceted navigation (filter by size, color, brand, price, etc.) is the #1 ecommerce SEO
challenge. Each filter combination creates a new URL, producing thousands of near-duplicate
pages with thin, overlapping content.

**The four approaches:**

| Approach | When to use | How |
|---|---|---|
| **Canonical to category page** | Most filter combinations | `<link rel="canonical">` on filtered pages → parent category URL |
| **noindex, follow** | Thin but crawlable (no-brand filters, wide price ranges) | Add `<meta name="robots" content="noindex, follow">` |
| **Disallow in robots.txt** | Combinations that create infinite crawl paths | `Disallow: /catalog/product_list/dir/` |
| **Index selected facets** | High-volume facet combos worth ranking (brand + category) | Remove canonical, add unique content, build proper internal links |

**Which facets to index:**
Only index facet combinations that:
1. Have measurable search volume (verify in keyword research)
2. Have a unique page title, H1, and meta description (not auto-generated duplicates)
3. Are worth crawling (have real product depth, not 1–2 products)

Examples of indexable facets: "Nike running shoes", "red dress", "waterproof hiking boots"
— when these represent high-volume keyword + product category combinations.

**Parameter handling in GSC:** In Google Search Console's old URL Parameters tool
(now largely deprecated), Google now handles parameter detection algorithmically.
Focus on canonical signals and robots.txt for control rather than the GSC parameter
settings.

## Pagination

For category pages with multiple pages of products:

**Modern approach:** Infinite scroll or load-more implemented with proper History API
(pushState) so each page state has a unique, crawlable URL. Ensure Google can access
page 2, 3, etc.

**Traditional pagination:** Use numeric pagination with links. Do not use
`rel="next"` / `rel="prev"` — Google no longer uses this as an indexing signal. Instead:
- Add a canonical on paginated pages pointing to page 1 (consolidates signals)
- Or keep each paginated page independently indexable (if products on pages 2+ have
  unique keyword relevance)
- Never block paginated pages in robots.txt

**Generally recommended:** Canonical all paginated pages to page 1. Products on page 5
of a category are rarely the priority indexation target.

## Duplicate content in ecommerce

Ecommerce generates duplicate content structurally:

**Product variant duplication:**
A product available in 10 colors with separate URLs for each creates near-duplicate pages.
Solution options:
- Canonical all variants to the primary product URL
- Use a single URL with color/size selection managed by JavaScript (no new URL per variant)
- Only create separate URLs for variants with significant content differentiation

**Manufacturer description duplication:**
Using manufacturer-supplied product descriptions creates content identical to every
other retailer selling the same product.
Solution: Write unique product descriptions for every product. Prioritize by:
1. Best-selling products first
2. Products with the most organic traffic potential
3. Any product where the manufacturer description is low-quality

**Boilerplate thin content:**
Category pages with no introductory text, or product pages with only a product name
and SKU. These are pure thin content.
Solution: Prioritize adding content to pages with the most traffic potential.

## Ecommerce internal linking

With large catalogs, internal linking is the primary mechanism for:
- Passing authority from high-DR category pages down to product pages
- Ensuring crawlers find all products (not just what's in the sitemap)
- Connecting related products and categories

**Internal linking model for ecommerce:**
- Each category page links to its subcategories and featured/best-selling products
- Each product page links to: its category, related products, complementary products
- Blog content links to relevant product and category pages ("See our full range of...")
- Homepage links to top-performing categories
- Breadcrumbs provide hierarchical links on every product and category page

**Cross-selling and related products** — "You might also like" and "Frequently bought
together" modules are SEO assets if they use crawlable anchor links with descriptive
anchor text (not just product images with no text).

## Ecommerce XML sitemaps

For large catalogs:
- Separate sitemaps by section: `sitemap-categories.xml`, `sitemap-products.xml`,
  `sitemap-blog.xml`
- Limit each sitemap file to 50,000 URLs or 50MB uncompressed
- Use a sitemap index file to reference all sub-sitemaps
- Only include indexable, canonical URLs in sitemaps (never include noindex pages,
  paginated pages with canonical to page 1, or parameter URLs)
- Include `<lastmod>` with accurate modification dates — helps Google prioritize crawls
  of recently updated products

## Platform-specific notes

| Platform | Key SEO considerations |
|---|---|
| **Shopify** | canonical URLs auto-generated but duplicate `/collections/X/products/Y` and `/products/Y` paths; customize title/meta via theme; apps for schema |
| **WooCommerce** | Use an SEO plugin; configure faceted navigation via plugin; watch for tag/attribute archive URLs creating thin content |
| **Magento** | Powerful SEO controls; configure URL rewrites, layered navigation, and canonical settings in admin |
| **BigCommerce** | Good built-in SEO; watch for faceted search URL explosion |
| **Custom** | Full control; implement all SEO elements from scratch per this skill |

## Structured data for ecommerce

- **Product + Offer schema** — required for Google Shopping-style organic rich results
  (price, availability, rating). See **product-page-seo** for full implementation.
- **BreadcrumbList** — on every category and product page.
- **ItemList** — on category pages listing products (optional but enhances carousel
  opportunities).
- **Organization** — site-wide.

## Output format

1. **Architecture audit** — current URL structure mapped; depth analysis; orphan products.
2. **Category page optimization checklist** — priority categories with title, H1, meta
   description, and content recommendations.
3. **Faceted navigation strategy** — which facets to index, canonical, noindex, or block.
4. **Duplicate content report** — variant duplication, manufacturer description coverage,
   thin page identification.
5. **Internal linking map** — priority cross-links between categories, products, and blog.
6. **Sitemap audit** — what's included/excluded; sitemap structure recommendation.
7. **Platform-specific SEO checklist** — based on the store's platform.

See [references/faceted-url-patterns.md](references/faceted-url-patterns.md) for an at-a-glance map of how to handle each faceted/parameter URL pattern.

## Common pitfalls

- **Letting faceted navigation index millions of thin filter URLs,** drowning the catalog in duplicate content and crawl waste.
- **Using manufacturer descriptions verbatim,** creating content identical to every other retailer selling the product.
- **404-ing out-of-stock or discontinued products** instead of keeping or redirecting them, discarding ranking equity.
- **Thin category pages** (just a product grid, no content) competing for the highest-volume commercial keywords.
- **Optimizing product pages while neglecting category pages,** which are usually the bigger organic opportunity.

## Related Skills

- **product-page-seo** — individual product page optimization and schema.
- **faceted-navigation** — deep dive into the crawl budget and URL strategy.
- **crawl-budget-management** — crawl efficiency for large catalogs.
- **schema-markup** — Product, Offer, and BreadcrumbList schema.
- **site-architecture** — architecture principles applied to ecommerce.
- **technical-seo-audit** — ecommerce-specific technical checks.
