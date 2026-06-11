---
name: international-seo
description: >-
  Implement international SEO — hreflang implementation, multilingual vs. multiregional
  strategy, URL structure for international sites (ccTLDs, subdomains, subdirectories),
  content localization requirements, geo-targeting in GSC, international site audit,
  and market entry SEO planning. Use when the request is to set up international SEO,
  implement hreflang, expand a site to new countries or languages, fix hreflang errors,
  audit an international site, choose between ccTLD vs. subdomain vs. subdirectory, or
  improve rankings in a specific country. Trigger on: "international SEO", "hreflang",
  "multilingual SEO", "multiregional SEO", "country targeting", "translate site SEO",
  "global SEO", "expand to new markets", "ccTLD vs subdirectory", or
  "geo-targeting Search Console".
  Pairs with `technical-seo-audit`, `site-architecture`, and `keyword-research`.
metadata:
  version: 0.1.0
---

# International SEO

This skill implements **international SEO** for sites targeting users in multiple
countries or languages. International SEO solves the core problem: telling Google
which page to show to which user based on language and geographic location. Without
proper signals, Google may show the English (US) version to French speakers, or the
UK version to US users — losing rankings in every target market.

## When to use this skill

- Launching a site in a new country or language for the first time.
- The site already has multiple language/country versions but hreflang is missing,
  broken, or incomplete.
- GSC is showing impressions in target countries but poor click-through or rankings.
- Content is being translated but SEO signals are not being adapted per market.
- Investigating why the site ranks in the wrong country or serves the wrong language version.
- Planning a multi-market SEO roadmap.

## Before you start

Decide the URL structure (ccTLD vs. subdomain vs. subdirectory) before any
implementation — it is the most permanent decision here. Map every target
language/region pair and confirm each has its own indexable, canonical URL. Read
`seo-foundation.md` for the target markets.

## Step 1: Define the international strategy

**Multilingual vs. multiregional — different problems:**

| Type | Definition | Example |
|---|---|---|
| **Multilingual** | Different languages for different users | English + French + Spanish versions |
| **Multiregional** | Same language, different regions | US English vs. UK English vs. AU English |
| **Both** | Different languages AND regions | French (France), French (Canada), English (US), English (UK) |

**Key questions before implementation:**
1. Which specific countries/languages are being targeted?
2. Will content be fully translated (recommended) or just adapted (acceptable for
   same-language multiregional)?
3. Is there a separate team or content workflow for each market?
4. What is the authority level of each regional version (new domain/subdomain vs.
   inherited from main domain)?

## Step 2: URL structure selection

The URL structure choice is the most permanent decision in international SEO. Choose
before launching any international content.

| Structure | Example | Pros | Cons |
|---|---|---|---|
| **ccTLD** (country code TLD) | `example.de`, `example.fr` | Strongest geo-targeting signal; separate link profile | Higher cost; separate site authority to build |
| **Subdomain** | `de.example.com`, `fr.example.com` | Easy to set up; separate geo-targeting in GSC | Shared main domain authority partially split; treated somewhat separately by Google |
| **Subdirectory** | `example.com/de/`, `example.com/fr/` | Inherits full root domain authority; easiest to manage | Geo-targeting via GSC and hreflang only (no TLD signal) |
| **URL parameters** | `example.com?lang=de` | Avoid | Poor crawlability; Google cannot reliably identify |

**Recommendation for most sites:** Subdirectory structure (`example.com/[lang-country]/`).
It inherits root domain authority and is straightforward to implement with hreflang.

**When to use ccTLD:** Large enterprises with dedicated regional brands and teams who
need the strongest possible geo-targeting signal. Requires building separate domain
authority for each TLD.

## Step 3: Hreflang implementation

Hreflang tells Google which page to serve to which language/region combination. Without
it, Google guesses — and guesses wrong often enough to hurt rankings.

**Hreflang tag syntax:**

```html
<link rel="alternate" hreflang="en-US" href="https://example.com/en-us/page/" />
<link rel="alternate" hreflang="en-GB" href="https://example.com/en-gb/page/" />
<link rel="alternate" hreflang="fr-FR" href="https://example.com/fr-fr/page/" />
<link rel="alternate" hreflang="fr-CA" href="https://example.com/fr-ca/page/" />
<link rel="alternate" hreflang="x-default" href="https://example.com/page/" />
```

**Hreflang rules (all must be followed for correct implementation):**

1. **Self-referential:** Every page must include its own hreflang tag pointing to itself.
2. **Bidirectional:** If page A links to page B in hreflang, page B must also link back
   to page A. Missing return tags cause Google to ignore the hreflang set.
3. **All pages in the set must be included:** If there are 5 language versions, all 5
   pages in the set must reference all 5 pages.
4. **x-default tag:** The `x-default` value indicates the page to show when no other
   hreflang matches — typically the main English (US) or international version.
5. **Canonical consistency:** The hreflang alternate URLs must match the canonical URLs
   exactly. If the French page self-canonicalizes to a different URL, hreflang breaks.

**Language codes:** Use ISO 639-1 language codes (`en`, `fr`, `de`, `zh`, `ar`).
**Country codes:** Use ISO 3166-1 Alpha-2 codes (`US`, `GB`, `CA`, `FR`, `DE`).

**Combined:** Use `language-COUNTRY` format: `en-US`, `en-GB`, `fr-FR`, `fr-CA`,
`zh-CN`, `zh-TW`.

**Language-only (no country):** Use `lang` only when targeting all regions for that
language: `hreflang="es"` targets all Spanish speakers regardless of country.

**Where to place hreflang:**
- `<head>` section of every page in the set (HTML implementation)
- XML sitemap (alternative to HTML — specify all hreflang relationships per URL)
- HTTP header (for non-HTML files like PDFs)

**XML sitemap hreflang implementation (recommended for large sites):**

```xml
<url>
  <loc>https://example.com/en-us/page/</loc>
  <xhtml:link rel="alternate" hreflang="en-US" href="https://example.com/en-us/page/" />
  <xhtml:link rel="alternate" hreflang="en-GB" href="https://example.com/en-gb/page/" />
  <xhtml:link rel="alternate" hreflang="fr-FR" href="https://example.com/fr-fr/page/" />
  <xhtml:link rel="alternate" hreflang="x-default" href="https://example.com/page/" />
</url>
```

## Step 4: Hreflang audit — common errors

| Error | Cause | Fix |
|---|---|---|
| Missing return tags | Page A links to B but B doesn't link back to A | Add return tags to all alternate pages |
| Wrong language code | Using `en-uk` instead of `en-GB` | Use ISO 3166-1 for country (uppercase) |
| Canonical mismatch | Hreflang URL differs from page's self-canonical | Align canonical and hreflang URLs exactly |
| Missing x-default | No fallback for unlisted regions | Add `x-default` hreflang |
| Non-indexable URL in hreflang | hreflang pointing to noindex or 404 page | Ensure all hreflang URLs are indexable |
| Partial implementation | Only some pages in the set have hreflang | Implement across all pages in every language version |

**Audit tools:**
- a site crawler: hreflang export and validation
- a site-audit tool: hreflang errors report
- a site-audit tool: hreflang issues

## Step 5: Content localization

**Translation is not localization.** A translated page ranks in a target language
market, but a localized page ranks AND converts. Localization involves:

- **Keyword research per market** — keywords are not directly translatable. A French
  speaker may search differently than a direct translation of the English keyword. Run
  native keyword research in each target language.
- **Currency, units, and formats** — prices in local currency; dates in local format;
  measurements in local units (metric vs. imperial).
- **Cultural references** — idioms, examples, and cultural assumptions that don't
  translate.
- **Local trust signals** — testimonials from local customers; region-specific case
  studies; local contact information (local phone number, local address).
- **Payment methods** — mentions of local preferred payment systems (SEPA for EU,
  PayID for AU, etc.).
- **Legal disclaimers** — some markets have legal requirements for disclosures,
  VAT statements, or GDPR notices.

**Machine translation:** Acceptable as a starting point for low-priority pages; never
acceptable as the final version for high-value pages. Always have a native speaker
review translations before publishing.

## Step 6: Geo-targeting setup

**Google Search Console:** Set the geographic target for subdirectories or subdomains
(not ccTLDs — their TLD already signals geography):
- GSC → Property Settings → International Targeting → Country tab
- Set the target country for each subdomain/subdirectory property separately

**Bing Webmaster Tools:** Similar geo-targeting option for Bing international visibility.

## International SEO audit checklist

- [ ] URL structure chosen and documented
- [ ] Hreflang implemented on all pages across all language versions
- [ ] All hreflang tags are bidirectional and self-referential
- [ ] x-default tag present
- [ ] Language and country codes are correct ISO format
- [ ] No hreflang tags pointing to noindex or 404 pages
- [ ] Canonical URLs match hreflang URLs exactly
- [ ] GSC geo-targeting configured for subdomains/subdirectories
- [ ] Keyword research done natively in each target language
- [ ] Content reviewed by native speaker for each market
- [ ] Local trust signals and formatting adapted per market
- [ ] Separate sitemaps submitted per language/country version in GSC

## Output format

1. **International strategy brief** — target markets, URL structure decision with
   rationale, content ownership plan.
2. **Hreflang implementation guide** — correct hreflang sets for all target pages in
   all languages; XML sitemap example or HTML template.
3. **Hreflang audit results** — existing errors with specific fix for each.
4. **Market keyword research** — native keyword research for each target language
   (primary queries and intent mapping).
5. **Localization checklist** — per-market content requirements beyond translation.
6. **GSC setup instructions** — geo-targeting configuration per property.

## Tool: Hreflang Validator

Check a page's hreflang cluster — valid codes, self-reference, x-default, duplicates:

```bash
python scripts/hreflang_validator.py --url https://example.com/en-us/page/
```

> Optional. Validates one page's declared cluster; run it on each alternate to confirm
> return tags. Requires Python 3 (standard library only).

See [references/hreflang-codes.md](references/hreflang-codes.md) for correct hreflang code tables, common mistakes, and the four cluster rules.

## Common pitfalls

- **Hreflang without return references** (page A points to B but B doesn't point back), so Google ignores the whole set.
- **Wrong codes** — `en-uk` instead of `en-GB`, or a region code used where a language code belongs.
- **Hreflang URLs that conflict with the page's own canonical,** breaking the cluster.
- **Auto-translating and shipping it as final.** Translation isn't localization, and machine output erodes trust and rankings.
- **IP-based auto-redirects** that trap Googlebot (which crawls from the US) in the wrong regional version.

## Related Skills

- **technical-seo-audit** — hreflang errors as part of the technical audit.
- **site-architecture** — URL structure decisions for international.
- **keyword-research** — native keyword research for each target market.
- **site-migration** — when restructuring a site to add proper international structure.
- **seo-foundation** — update seo-foundation.md with international target market data.
