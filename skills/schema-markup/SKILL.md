---
name: schema-markup
description: >-
  Implement, audit, and validate schema markup (structured data) for rich results in
  Google Search — Organization, Article, Product, FAQPage, LocalBusiness, BreadcrumbList,
  HowTo, VideoObject, Event, and other Schema.org types that improve SERP appearance,
  CTR, and Knowledge Graph entity recognition. Works for any site and any CMS. Use when
  the request is to add schema markup, implement structured data, get rich results, fix
  structured data errors in Search Console, validate schema, add schema for products or
  reviews or articles, or improve SERP appearance with star ratings or FAQ accordions.
  Trigger on: "schema markup", "structured data", "rich results", "JSON-LD",
  "Schema.org", "add schema to", "fix structured data errors", "star ratings in search",
  "FAQ rich results", "product schema", or "Organization schema".
  Pairs with `technical-seo-audit`, `featured-snippet-optimization`, and `entity-seo`.
metadata:
  version: 0.1.0
---

# Schema Markup

This skill implements, audits, and validates **Schema.org structured data** (JSON-LD) to
unlock rich results in Google Search, strengthen entity recognition in the Knowledge
Graph, and improve organic CTR. While schema markup is not a direct ranking factor,
pages with valid structured data earn rich results (star ratings, FAQ accordions, price
displays) that make the listing larger and more clickable, lifting organic CTR.

Structured data also feeds Google's AI Overviews and entity-verification systems, making
it a bridge between traditional SEO and AI-search visibility.

See [../../references/schema-cookbook.md](../../references/schema-cookbook.md) for
ready-to-implement JSON-LD recipes for all major schema types.

## When to use this skill

- A site has no structured data and needs a baseline schema implementation.
- GSC Enhancements report shows structured data errors or warnings.
- Content pages are not showing rich results despite being eligible.
- Setting up a new site template and needing schema on every page type.
- Adding schema to improve CTR for a specific page or template.
- Schema needs to be validated before or after deployment.

## Before you start

Identify the site's key page types (homepage, blog posts, product pages, location
pages, FAQ pages, etc.). Each page type may need different schema. Read
`seo-foundation.md` for the entity facts (organization name, URL, social profiles)
needed for Organization schema.

## Schema types by page

| Page type | Required schema | Optional schema |
|---|---|---|
| **Homepage / About** | Organization | WebSite, BreadcrumbList |
| **Blog post / Article** | Article or BlogPosting | Person (author), BreadcrumbList |
| **Author bio page** | Person | Organization |
| **Product page** | Product + Offer | AggregateRating, BreadcrumbList |
| **Local business (any page)** | LocalBusiness | OpeningHoursSpecification |
| **FAQ page** | FAQPage | |
| **How-to article** | HowTo | Article |
| **Recipe** | Recipe | AggregateRating |
| **Event listing** | Event | Offer |
| **Video page / embed** | VideoObject | |
| **News article** | NewsArticle | |
| **Review/comparison** | AggregateRating | Product |

## Implementation format

Always use **JSON-LD** (JavaScript Object Notation for Linked Data) in a `<script>` tag
in the `<head>` or `<body>` of the page. This is Google's preferred format because it
is easy to update without changing page HTML and does not interfere with visual design.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  ...
}
</script>
```

Do not use Microdata or RDFa for new implementations. JSON-LD is the modern standard.

## Implementation workflow

**Step 1: Audit current schema**
- Run a site crawl with structured data extraction enabled.
- Or use a site-audit tool's structured-data report.
- Check GSC Enhancements tab for existing schema types and their error status.
- List: what schema types are currently implemented, which templates have them, and
  what errors or warnings exist.

**Step 2: Map schema types to page templates**
Based on the table above, define which schema types belong on which templates. Implement
at the template level — not page by page — so that every new page on the template
automatically gets schema.

**Step 3: Implement JSON-LD**
Use the recipes from
[../../references/schema-cookbook.md](../../references/schema-cookbook.md) as starting
points. Fill all real values:
- Organization: official name, URL, logo, contact, sameAs (social profiles)
- Article: headline, author (linked to Person), publisher (linked to Organization),
  datePublished, dateModified
- Product: name, image, description, sku, offers (price, availability, currency)
- LocalBusiness: name, address, phone, hours, geo coordinates

**Step 4: Connect the entity graph**
Schema markup is most powerful when entities are linked:
- Article → author (Person) → worksFor (Organization)
- Product → brand (Brand) → parent (Organization)
- LocalBusiness → sameAs (Google Business Profile, Yelp, Facebook)

These connections build a machine-readable entity graph that feeds Google's Knowledge
Graph and AI interpretation.

**Step 5: Validate**
Before deploying any schema:
- Test at: schema.org/SchemaVersion and Google Rich Results Test (search.google.com/test/rich-results)
- Fix all errors (not warnings — some warnings are acceptable)
- Verify the markup describes content actually on the page

**Step 6: Monitor in GSC**
After deployment:
- Check GSC Enhancements for the new schema type.
- Allow 2–4 weeks for Google to re-crawl and process the markup.
- Monitor for new errors that may arise from edge cases (missing fields, wrong data
  types, formatting inconsistencies).

## Common errors and fixes

| Error | Cause | Fix |
|---|---|---|
| Missing required field | Required property absent (e.g., `name` for Product) | Add the missing property |
| Invalid date format | Date not in ISO 8601 format (YYYY-MM-DD) | Reformat: `"2026-06-09"` |
| Invalid URL format | URL without protocol or with spaces | Ensure full URL: `"https://..."` |
| Value is not a string | Wrong data type (number where string expected) | Wrap in quotes |
| Orphan entity | Article with no linked author or publisher | Add `author` and `publisher` properties |
| Schema not in HTML | JSON-LD only in a React state, not rendered to HTML | Ensure schema renders in server-side HTML |
| Phantom markup | Marking up content not visible on page | Only mark up visible on-page content |

## sameAs — the entity anchor

The `sameAs` property in Organization, Person, and LocalBusiness schema is the most
important entity signal. It connects the schema entity to authoritative external
profiles, allowing Google to verify and enrich its Knowledge Graph entry.

**Include in Organization sameAs:**
- LinkedIn company page
- Twitter/X profile
- Wikipedia article (if one exists)
- Wikidata entity URL
- Crunchbase profile (for companies)
- Official directory listings
- Google Business Profile

**The rule for sameAs:** Only link to profiles you control and that are definitively
about your entity. Linking to a page about a different entity with the same name is
worse than no sameAs.

## Schema for ecommerce

For ecommerce, Product schema with Offer is required to unlock Google Shopping-style
rich results in organic search. Key properties:
- `price` and `priceCurrency`
- `availability` (InStock / OutOfStock / PreOrder)
- `priceValidUntil`
- `shippingDetails` (Google's return/shipping policy requirements for enhanced listings)
- `aggregateRating` (if reviews are present)

The full recipe is in [../../references/schema-cookbook.md](../../references/schema-cookbook.md).

## Tool: Schema Generator

Generate JSON-LD from a configuration file:

```bash
python scripts/generate_schema.py --type organization --input org.json
python scripts/generate_schema.py --type article --input article.json
```

> Optional. Outputs a `<script type="application/ld+json">` block ready to paste into
> a page template. Requires Python 3 (standard library only).

## Output format

1. **Schema audit** — current schema coverage by page type; error list from GSC.
2. **Schema map** — which schema types to implement on which templates.
3. **JSON-LD blocks** — complete, validated JSON-LD for each page template.
4. **Entity connection diagram** — Organization → Person → Article relationships.
5. **sameAs list** — verified external profiles to include in Organization schema.
6. **Validation report** — GSC Enhancements status after implementation.

## Common pitfalls

- **Marking up content that isn't visible on the page** — a structured-data guidelines violation that risks manual actions.
- **Hand-coding schema per page** instead of at the template level, so new pages ship without it.
- **Treating schema as a ranking factor.** It enables rich results and entity clarity but is not itself a ranking boost.
- **Leaving validation errors unfixed** (missing required fields, wrong date formats), which disqualifies the rich result entirely.
- **Marking up Google-sourced reviews (e.g., GBP) as first-party AggregateRating** — a policy violation.

> Only mark up content and reviews that genuinely exist on the page and belong to the entity; validate every change in the Rich Results Test before deploying.

## Related Skills

- **technical-seo-audit** — structured data as part of the overall audit.
- **eeat-optimization** — Person and Organization schema as E-E-A-T signals.
- **local-seo-foundation** — LocalBusiness schema for local SEO.
- **ecommerce-seo** — Product and Offer schema for ecommerce.
- **featured-snippet-optimization** — FAQPage and HowTo schema for SERP features.
- **entity-seo** — sameAs and Knowledge Graph connections in depth.
