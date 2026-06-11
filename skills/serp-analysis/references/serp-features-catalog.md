# SERP Features Catalog

A reference for every common Google SERP feature: what triggers it, who it favors, and how
to win or defend it. Use it alongside the `serp-analysis` workflow when you map the real
estate on a results page.

## How to read the SERP

Before cataloguing features, classify the page:
- **Dominant intent** — informational, commercial investigation, transactional, navigational.
- **Dominant result type** — articles, product/category pages, tools, videos, forums, local.
- **Feature density** — how much of above-the-fold is organic vs. features. High density =
  fewer organic clicks even at #1.

## Feature reference

| Feature | Triggered by | Favors | How to win / defend |
|---|---|---|---|
| **Featured snippet** | Definition, how-to, question queries | A top-10 page with a clean, extractable answer | 40–60 word answer directly under a matching H2; correct format (¶/list/table) |
| **People Also Ask (PAA)** | Most informational queries | Concise Q&A content | Add an FAQ block answering the PAA questions in 30–50 words; FAQPage schema |
| **AI Overview** | Informational, increasingly commercial | Strong-E-E-A-T pages already in the top 5 | Same structure as featured snippets; accuracy and entity clarity |
| **Knowledge Panel** | Entity/brand queries | Recognized entities | Entity SEO: Wikidata, Organization schema, consistent NAP/sameAs |
| **Image pack** | Visual queries ("ideas", products, how things look) | Pages with strong original images | image-seo: descriptive alt + filenames, unique images, fast load |
| **Video / video carousel** | "how to", tutorials, reviews | YouTube and pages with VideoObject | video-seo: matching title, chapters, VideoObject schema |
| **Top stories** | Newsworthy / trending queries | News-eligible publishers | Fresh, newsworthy content; Article schema; (news sites) Google News eligibility |
| **Local pack (3-pack)** | Local intent / "near me" | GBP proximity + prominence | local-seo-foundation + google-business-profile; reviews; citations |
| **Sitelinks** | Navigational / brand queries | The authoritative result for the query | Clear site architecture and internal linking; strong brand signal |
| **Shopping / Popular products** | Product queries | Merchant feeds + Product schema | product-page-seo: Product+Offer schema, competitive pricing/shipping data |
| **Reviews / star ratings** | Product, recipe, software queries | Pages with valid review markup | Genuine first-party reviews + AggregateRating schema |
| **Sitelinks search box** | Big brand/navigational | The brand's own domain | WebSite schema with `potentialAction` (Google decides) |
| **FAQ / How-to rich result** | Q&A and step content | Pages with the matching schema | FAQPage / HowTo schema on genuinely matching content |
| **Discussions and forums** | Experience/opinion queries | Reddit, Quora, niche forums | Community presence; for brands, an active forum/help community |
| **Twitter/X carousel** | Brand/person/news queries | Active verified profiles | Maintain an active, on-topic profile |
| **Things to know / Refine** | Broad informational | Comprehensive sources | Topical depth; cover the sub-questions Google surfaces |

## What feature presence tells you

- **Featured snippet present** → there's a "position zero" to steal if you rank top-10.
- **AI Overview present** → expect a lower organic CTR; aim to be a cited source, and weight
  the query's value accordingly.
- **Shopping / local pack present** → commercial/local intent is dominant; an informational
  article will struggle here.
- **Video/image packs** → Google wants media; a text-only page may be incomplete.
- **Forums/discussions ranking** → users want real experience; first-hand, opinionated
  content (and community presence) wins over corporate copy.

## Estimating the real click opportunity

Even at #1, features shift clicks away from the organic list:
- On a clean SERP, position 1 takes the large majority of clicks.
- Featured snippet + PAA + AI Overview stacked → top organic CTR drops sharply.
- Local pack or shopping present → a large share of clicks leaves the organic list entirely.

Use this site's own Search Console CTR-by-position data instead of any generic curve, and
let it decide whether to fight for organic #1, target the feature itself, or pass on a query
whose clicks are mostly captured by features.
