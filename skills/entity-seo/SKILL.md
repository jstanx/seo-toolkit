---
name: entity-seo
description: >-
  Optimize for entity recognition and Knowledge Graph inclusion — entity establishment,
  sameAs linking, structured data for entity verification, Wikipedia/Wikidata presence,
  Knowledge Panel management, brand entity consolidation, and entity co-occurrence
  signals. Use when the request is to get a Knowledge Panel, establish brand entity,
  optimize for entity-based search, connect entity profiles, improve Knowledge Graph
  presence, or get Google to recognize the site as an authoritative entity. Trigger on:
  "entity SEO", "Knowledge Graph", "Knowledge Panel", "entity recognition", "sameAs",
  "Wikipedia SEO", "Wikidata", "brand entity", "entity optimization", "Google Knowledge
  Graph presence", or "establish brand entity".
  Pairs with `schema-markup`, `eeat-optimization`, and `local-seo-foundation`.
metadata:
  version: 0.1.0
---

# Entity SEO

This skill optimizes for **Google's entity-based understanding of the web** — where
Google indexes and ranks not just documents but entities: real-world things (people,
businesses, products, topics, events) and the relationships between them. Entity SEO
establishes and strengthens the brand's entity in Google's Knowledge Graph, connects
entity profiles across the web, and signals topical authority through entity
co-occurrence patterns.

Entity optimization underpins AI Overview candidacy, Knowledge Panel appearance, and
long-term brand authority in Google's increasingly entity-first search systems.

## When to use this skill

- The brand has no Knowledge Panel and you want Google (and AI surfaces) to recognize it as a distinct entity.
- Google confuses the brand with a similarly named entity, or describes it incorrectly.
- Building machine-readable identity: Organization/Person schema, `sameAs`, Wikidata.
- Establishing entity foundations for a new brand, or consolidating inconsistent facts across the web.

## Before you start

Search the brand logged-out (incognito) and note any existing Knowledge Panel and
what it shows; search Wikidata for an existing entity. Read `seo-foundation.md` for the
exact legal name, founding facts, and official profiles. Inconsistent naming or NAP
across the web is the first thing to fix.

## Why entity SEO matters

Google's search systems evolved from purely document-based matching (keywords on pages)
to entity graph-based understanding. The Knowledge Graph allows Google to:

- Understand what a brand *is*, not just what it's associated with
- Connect brand mentions across the web into a unified entity profile
- Verify facts and relationships between entities without needing a web page for every claim
- Preferentially rank entities it can verify and confirm over anonymous content

Sites and brands with strong entity signals rank more consistently, recover faster from
algorithm updates, and are more likely to be cited in AI Overviews and featured snippets.

## Step 1: Entity audit

Before building entity signals, establish what Google currently knows about the entity.

**Check 1: Does the brand have a Knowledge Panel?**
Google search the brand name (from a logged-out browser). If a Knowledge Panel appears
on the right side, the entity exists in the Knowledge Graph. Note what information it
shows and what is missing.

**Check 2: What information is in the panel?**
- Name and description
- Website URL
- Social profiles listed
- Logo / brand image
- Founded date, headquarters, type
- "People also search for" entities (entity context)

**Check 3: Are there entity confusions?**
Is the brand name shared with another entity? Does Google sometimes show the wrong
entity in search for the brand name? This requires disambiguation work.

**Check 4: Wikidata entity**
Search wikidata.org for the brand name. Does a Wikidata entity exist? Wikidata is one
of the primary Knowledge Graph data sources Google uses for entity verification.

## Step 2: Establish the entity foundation

If the brand does not have a Knowledge Panel or Wikidata entity, establish the
foundation:

**Google Business Profile** — for any business with a physical location or local
presence, GBP is the fastest path to Knowledge Graph recognition. Fully complete the
profile and verify the location.

**Wikipedia** — the highest-trust entity signal for Google. If the brand meets Wikipedia's
notability standards (significant third-party coverage in reliable sources), create or
request a Wikipedia article. Wikipedia's notability bar is high; do not create an article
for a brand that has not been covered by reliable independent sources.

**Wikidata** — lower barrier than Wikipedia and directly feeds the Knowledge Graph.
Create a Wikidata entity even if the brand is not notable enough for Wikipedia. Include:
- Official name (`label`)
- Instance of: `business` or `organization`
- Website URL (`official website`)
- Country (`country of citizenship` / `country`)
- Founded date (`inception`)
- Industry (`industry`)
- `sameAs` connections to official profiles

**Why Wikidata matters:** Google's Knowledge Graph is partially populated from Wikidata.
A correctly structured Wikidata entry with proper sameAs links is a strong entity
verification trigger.

## Step 3: Build the sameAs network

The `sameAs` property in schema markup links the on-site entity definition to all
external profile pages. This network of corroborated identity is how Google verifies
an entity is who they claim to be.

**Organization sameAs — minimum recommended set:**

```json
"sameAs": [
  "https://www.linkedin.com/company/[company-handle]",
  "https://twitter.com/[handle]",
  "https://www.facebook.com/[page]",
  "https://www.instagram.com/[handle]",
  "https://en.wikipedia.org/wiki/[Article_Title]",
  "https://www.wikidata.org/wiki/Q[entity-id]",
  "https://www.crunchbase.com/organization/[company]",
  "https://g.co/kgs/[knowledge-graph-id]"
]
```

**Profile pages to claim and maintain:**
- LinkedIn (company page, fully complete)
- Twitter/X (verified if eligible)
- Facebook Business Page
- Instagram Business Profile
- YouTube channel
- Crunchbase (for technology/startup companies)
- AngelList / Wellfound (startups)
- BBB (Better Business Bureau, for US businesses)
- Industry-specific directories (claimed and accurate)

**The sameAs principle:** Only list profiles you control and that are definitively
about your entity. Each listed URL should show your brand name, logo, and description.

## Step 4: Consolidate entity signals across the web

**NAP consistency** (Name, Address, Phone): For any business, the exact same name,
address, and phone number must appear identically across all mentions, profiles, and
structured data. Variations create entity confusion.

**Brand mentions corroboration:** When media and other sites mention the brand, they
are signaling to Google that the entity has a footprint. Earn brand mentions through:
- Press coverage (see **digital-pr-seo**)
- Industry directory listings
- Partner and association pages
- Podcast appearances and speaking slots
- Contributor bylines in industry publications

**Entity co-occurrence:** When Google sees the brand mentioned consistently alongside
authoritative entities in the same topic space (other brand names, expert names, industry
terms, event names), it builds a topical entity graph. The brand gains authority by
proximity to established entities.

## Step 5: On-site entity optimization

**Organization schema** on every page (in site-wide header or footer):

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Exact Legal Brand Name",
  "url": "https://www.example.com",
  "logo": "https://www.example.com/logo.png",
  "description": "One clear sentence describing what the business does.",
  "foundingDate": "2018",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "City",
    "addressRegion": "State",
    "addressCountry": "US"
  },
  "contactPoint": {
    "@type": "ContactPoint",
    "contactType": "customer service",
    "email": "contact@example.com"
  },
  "sameAs": [
    "https://www.linkedin.com/company/your-company",
    "https://www.wikidata.org/wiki/Q00000000"
  ]
}
```

**About page entity content:**
The About page is often the page Google references for entity description. It should:
- State the exact brand name in the H1
- Describe what the company does, who it serves, and its founding story
- Include team bios with credentials (feeds Person entities)
- Include founding date, location, and key milestones
- Reference industry memberships and certifications

**Person entities** for key team members — author bio pages, executive profiles, and
founder pages with Person schema create Person entities connected to the Organization
entity. This strengthens the entity graph and E-E-A-T simultaneously.

## Step 6: Knowledge Panel management

If a Knowledge Panel already exists:
- **Claim it** via Google Business Profile or the "Claim this Knowledge Panel" option
  (for notable entities with a verified account in the niche).
- **Suggest edits** to incorrect information directly in the panel via the feedback
  button. Most edits reflect within 2–8 weeks.
- **Update source data** — the most reliable way to change panel content is to update
  the primary data sources (Wikidata, Wikipedia, official website schema). Google
  pulls from these rather than one-off edit requests.
- **Add a profile image** — submit via the claim process or ensure Google+ /g.co profile
  is populated (the Business Profile image is often the source for panel images).

## Output format

1. **Entity audit summary** — current Knowledge Panel status, Wikidata entity status,
   profile coverage, entity conflicts identified.
2. **sameAs profile list** — all existing profiles mapped; gaps to fill prioritized.
3. **Organization schema** — complete JSON-LD for the brand entity to implement
   site-wide.
4. **Person schema** — for key authors/executives with named bio pages.
5. **Wikidata entity draft** — structured data for the Wikidata entry if one doesn't
   exist.
6. **Entity consolidation plan** — NAP consistency fixes, profile claims needed,
   brand mention acquisition targets.

## Common pitfalls

- **Forcing a Wikipedia article without genuine notability** — it will be rejected and can draw unwanted scrutiny.
- **Inconsistent name and facts across site, socials, and directories,** which prevents Google from consolidating the entity.
- **`sameAs` pointing to profiles you don't control** or that describe a different entity — worse than no `sameAs`.
- **Treating a Knowledge Panel as something you "submit."** It is generated from corroborated sources — so fix the sources.
- **Expecting recognition from on-site schema alone;** off-site corroboration (mentions, citations) is what confirms an entity.

## Related Skills

- **schema-markup** — JSON-LD structured data for entity signals.
- **eeat-optimization** — entity verification strengthens Authoritativeness and Trust.
- **topical-authority** — entity co-occurrence signals that build topic authority.
- **local-seo-foundation** — entity establishment for local businesses via GBP.
- **digital-pr-seo** — brand mentions as entity corroboration signals.
