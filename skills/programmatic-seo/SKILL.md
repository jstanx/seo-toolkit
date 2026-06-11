---
name: programmatic-seo
description: >-
  Build programmatic SEO systems — template-based page generation at scale, data source
  strategy, template architecture, content differentiation requirements, URL structure,
  internal linking at scale, quality control, and the indexation strategy for large
  programmatically generated site sections. Works for any business with scalable data
  (locations, products, integrations, jobs, etc.). Use when the request is to build
  programmatic SEO, create pages at scale from a dataset, build location pages at scale,
  create integration directory pages, scale a jobs board, generate comparison pages from
  data, or systematically capture long-tail keyword traffic with templated content.
  Trigger on: "programmatic SEO", "pages at scale", "template-based SEO", "location
  pages at scale", "SEO data templates", "long-tail at scale", "database SEO",
  "directory SEO", or "automated page generation".
  Pairs with `keyword-research`, `ecommerce-seo`, and `content-strategy`.
metadata:
  version: 0.1.0
---

# Programmatic SEO

This skill builds **programmatic SEO systems** — scalable page generation architectures
that create hundreds or thousands of unique, rankable pages from structured data. Done
well, programmatic SEO captures enormous long-tail keyword surface area that manual
content creation cannot reach. Done poorly, it creates thin content at scale that
triggers Google's spam systems.

The model: **template × data = unique page**. The template defines the structure;
the data provides the unique content. Quality programmatic SEO requires that both the
template and the data create pages that are genuinely useful to users.

## When to use this skill

- A business has a scalable data source (locations, integrations, job listings,
  products, categories, comparison data) that maps to real user search queries.
- Manual content creation cannot reach the long-tail keyword surface area that exists
  in the niche.
- A competitor is ranking for thousands of similar pages and the business needs
  to compete at that scale.
- Building a marketplace, directory, or aggregator site.
- Adding a scalable section (location pages, comparison pages) to an existing site.

## Before you start

Validate the use case before building anything: confirm the keyword pattern has
real, repeatable demand across instances, and that the data source has enough unique,
accurate data per entity to make each page genuinely useful. Thin data is the difference
between programmatic SEO and a scaled-content penalty.

## The programmatic SEO decision: Is this a good use case?

Before building, validate that the use case meets the quality bar:

**Good programmatic SEO use cases (high data density + real user need):**
- **Location pages:** Service area business with 200 cities; each page answers real
  local queries with unique location data.
- **Integration/app directories:** SaaS tool with 100+ integrations; each page covers
  a specific tool-to-tool connection.
- **Job boards:** Each job listing is genuinely unique data (company, role, location,
  salary, description).
- **Product comparison pages:** "[Tool A] vs. [Tool B]" pages generated from a
  database of feature comparisons.
- **Real estate or property listings:** Each property is unique data.
- **Flights, hotels, events aggregators:** Each unique route/property/event with
  real data.

**Poor programmatic SEO use cases (thin data + low unique value):**
- Generating 10,000 nearly identical pages by swapping city names into a template
  with no location-specific data.
- Auto-generating "best [product] in [city]" pages with no actual local data about
  that product in that city.
- Creating "[keyword] + synonym" pages with the same content and a different word.

**The quality test:** Would a user who landed on this programmatic page get meaningfully
different and useful information compared to visiting any other page in the template?
If the answer is no — don't build it.

## Step 1: Define the data entity and keyword pattern

Identify the repeating entity type and the keyword pattern it satisfies:

| Entity | Keyword pattern | Example |
|---|---|---|
| Location | "[service] in [city]" | "accountants in Austin" |
| Integration | "[tool A] + [tool B] integration" | "Slack + Salesforce integration" |
| Comparison | "[tool A] vs. [tool B]" | "HubSpot vs. Salesforce" |
| Job | "[role] jobs in [city]" | "UX designer jobs in Chicago" |
| Use case | "[product] for [use case]" | "Notion for project management" |
| Recipe | "[ingredient] + [cuisine] + [meal type]" | "chicken Thai dinner recipes" |
| Real estate | "[bedrooms] bedroom homes in [area]" | "3 bedroom homes in Austin" |

**Validate search volume:** Run the keyword pattern through a keyword tool with a
representative sample (10–20 entity combinations). If the pattern has search volume
across multiple instances, the programmatic model is viable.

**Keyword research at scale:** Use keyword research tools with bulk export to pull
search volume for all entity combinations. Filter to those with measurable volume.

## Step 2: Audit the data source

Programmatic pages are only as good as the data behind them. Audit the data source:

**Data quality requirements:**
- **Completeness:** What percentage of entities have all required data fields? Partial
  data = thin page. Either fix the data or exclude incomplete entities from indexation.
- **Uniqueness:** What percentage of data fields are genuinely unique per entity? If
  80% of each page comes from the template and 20% from the data, the pages may be
  too similar.
- **Accuracy:** Is the data current and correct? Stale data (outdated prices, closed
  locations, old integration docs) creates pages that damage trust.
- **Depth:** Does the data for each entity support a useful 200–500 word page, or is
  it just a name and one data point?

**Minimum viable data per entity (example for location pages):**
- Location name, city, state, region
- Service area or address data
- At least 3–5 unique data points per location (hours, specializations, service
  coverage area, local testimonials, local team info)

## Step 3: Template architecture

The template is the HTML structure that all programmatic pages share. Design the
template to maximize unique data expression:

**Template design principles:**

1. **Data-rich sections:** Every section of the template should pull from the data.
   Avoid large blocks of identical boilerplate text that appears on every page verbatim.

2. **Modular uniqueness:** Design different template sections that are populated from
   different data fields. The more data fields used, the more unique each page.

3. **Sentence patterns that feel natural:** Template sentences should read like they
   were written for this entity specifically. "In [City], [Service] professionals
   typically [data-point]..." is better than a generic paragraph followed by data.

4. **Dynamic internal linking:** Generate internal links to related entities from data
   (e.g., the Austin page links to nearby cities; the Salesforce integration page links
   to other CRM integrations).

**Template sections for a location page example:**

```
H1: [Service] in [City], [State]

[3-4 sentences with: city-specific context, service description, unique data points]

"Services in [City]" section — populated from service coverage data

"Why [Business] in [City]" section — 2-3 city-specific selling points from data

Testimonials section — filtered to testimonials from this city (if available)

FAQ section — questions dynamically populated from location + service combination

Internal links — nearby cities, main service page, contact page
```

## Step 4: URL structure

URLs for programmatic pages should be:
- Descriptive and keyword-rich: `/services/[city-slug]/` or `/[tool-a]-[tool-b]-integration/`
- Consistent pattern across all pages in the set
- Generated deterministically from the entity data (no dynamic IDs)
- Clean (no parameters)

**Sitemap generation:** Auto-generate an XML sitemap for the programmatic section.
Only include pages that meet the quality bar (sufficient data). Update the sitemap
as new entities are added.

## Step 5: Internal linking at scale

Programmatic pages rank better when they are well-connected:

**Horizontal links (within the programmatic section):**
- Location pages link to nearby location pages
- Integration pages link to related integration pages ("Also see: [related tool] integrations")
- Comparison pages link to alternative comparisons ("Compare [tool A] with others")

**Vertical links (from authority pages to programmatic pages):**
- The main service page links to key city pages (at minimum, the top 10–20 by volume)
- Blog posts about the topic link to relevant programmatic pages in context
- The homepage or main navigation references the programmatic section

**Avoid:** Creating programmatic pages that are completely orphaned (no internal links
pointing to them except the sitemap). Orphan pages at scale are a crawl efficiency issue
and a quality signal risk.

## Step 6: Quality control and indexation strategy

**Pre-launch quality checks:**
1. Sample 20–30 programmatic pages (random sample, not cherry-picked). Review manually.
2. Check: Is each page substantially different from adjacent pages?
3. Check: Is the content useful to a real user?
4. Check: Are there any data rendering errors (empty fields, "[City]" placeholder showing)?
5. Check: Do all pages load correctly and meet CWV benchmarks?

**Staged indexation for large rollouts:**
For very large programmatic deployments (10,000+ pages), consider a staged rollout:
1. Launch with 500–1,000 pilot pages.
2. Monitor GSC Coverage and rankings for 6–8 weeks.
3. If the pilot pages are indexing and ranking, expand.
4. This approach avoids triggering quality signals on a mass rollout before the template
   is proven.

**Thin content remediation:**
If programmatic pages are indexed but ranking poorly or triggering quality concerns:
- Increase data density (add more unique data fields per entity)
- Noindex the lowest-data entities (fewest data fields, least unique content)
- Consolidate very-low-volume entities into a regional/category page instead

## Output format

1. **Use case validation** — keyword pattern + estimated search volume; quality bar
   assessment.
2. **Data audit** — completeness, uniqueness, and depth assessment of the data source.
3. **Template specification** — section-by-section template design with data fields
   mapped to each section.
4. **URL structure** — the URL pattern for the programmatic section.
5. **Internal linking spec** — horizontal and vertical link generation rules.
6. **Indexation strategy** — staged rollout plan if applicable; quality threshold for
   which entities to exclude.
7. **Quality checklist** — pre-launch review criteria.

## Common pitfalls

- **Swapping one variable into a template** to spin up thousands of near-identical pages — the scaled-content-abuse pattern Google penalizes.
- **Building before validating demand,** producing pages for keyword patterns nobody searches.
- **Sparse data per entity,** yielding thin pages that get crawled and then dropped ("crawled, not indexed").
- **Mass-launching the whole set at once** instead of piloting, so a quality problem hits the entire site before you catch it.
- **Orphaning programmatic pages** with no internal links beyond the sitemap.

> Programmatic pages must clear the same usefulness bar as hand-written ones — if a page wouldn't help a real user, don't generate it, and never fabricate the underlying data.

## Related Skills

- **ecommerce-seo** — product catalog pages as a programmatic SEO system.
- **crawl-budget-management** — managing crawl budget for large programmatic sections.
- **site-architecture** — URL structure and hierarchy for programmatic pages.
- **content-strategy** — programmatic pages as a distinct content tier.
- **local-seo-foundation** — location page SEO as a programmatic SEO use case.
