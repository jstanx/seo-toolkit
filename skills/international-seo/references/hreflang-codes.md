# Hreflang Codes & Patterns

Reference for building correct hreflang values and avoiding the mistakes that void a whole
cluster. Validate any page's declared cluster with the `hreflang_validator.py` tool.

## The format
`hreflang="language"` or `hreflang="language-REGION"`:
- **language** = ISO 639-1, **lowercase** (`en`, `fr`, `de`, `es`, `zh`, `pt`, `ar`).
- **REGION** = ISO 3166-1 alpha-2, **uppercase** (`US`, `GB`, `FR`, `CA`, `BR`, `CN`).
- Combined with a hyphen: `en-US`, `en-GB`, `fr-CA`, `pt-BR`, `zh-CN`, `zh-TW`.
- `x-default` for the fallback when no other tag matches.

## Common correct values
| Target | hreflang |
|---|---|
| English, United States | `en-US` |
| English, United Kingdom | `en-GB` *(not `en-uk`)* |
| English, all regions | `en` |
| Spanish, Spain | `es-ES` |
| Spanish, Mexico | `es-MX` |
| Spanish, all regions | `es` |
| French, France | `fr-FR` |
| French, Canada | `fr-CA` |
| Portuguese, Brazil | `pt-BR` |
| Chinese, simplified (mainland) | `zh-CN` |
| Chinese, traditional (Taiwan) | `zh-TW` |
| Fallback for everyone else | `x-default` |

## Frequent mistakes
- **`en-uk`** — wrong; the country code for the UK is `GB`. Use `en-GB`.
- **Uppercase language / lowercase region** — `EN-us` is invalid; it's `en-US`.
- **Using a language as a region or vice versa** — `en-EN` is wrong.
- **Region without language** — hreflang must always start with a language.

## The four rules that actually break clusters
1. **Self-referential** — every page in the set lists *itself*.
2. **Bidirectional (return tags)** — if A lists B, B must list A. Missing return tags →
   Google ignores the entire set.
3. **All members listed on every page** — 5 versions → each page lists all 5 (+ x-default).
4. **Canonical agreement** — each hreflang URL must match that page's own canonical. A page
   that self-canonicalizes elsewhere breaks its hreflang.

## Where to put it (pick one, be consistent)
- **HTML `<head>`** `<link rel="alternate" hreflang="…" href="…">` — simplest.
- **XML sitemap** `<xhtml:link>` per URL — best for large sites (no page-weight cost).
- **HTTP header** — for non-HTML files (PDFs).

Do not mix methods for the same URLs; pick one source of truth.
