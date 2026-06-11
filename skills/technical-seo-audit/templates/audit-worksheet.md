# Technical SEO Audit Worksheet

> Work top to bottom. Mark each item Pass / Fail / N/A and assign a severity. Severity:
> **Critical** (blocks indexing or ranking, or creates risk) · **High** (material ranking
> impact) · **Medium** (worth fixing) · **Low** (polish). Lead the report with Criticals.

## 1. Crawlability
- [ ] robots.txt present and not blocking important sections — *Pass/Fail · sev:*
- [ ] No accidental `Disallow:` on JS/CSS or money pages —
- [ ] XML sitemap exists, is referenced in robots.txt, submitted in GSC —
- [ ] Sitemap contains only indexable, canonical, 200-status URLs —
- [ ] Crawl reaches all priority templates within 3–4 clicks —

## 2. Indexation
- [ ] GSC Coverage: "Indexed" count matches expectation —
- [ ] No important pages in "Crawled — currently not indexed" (quality signal) —
- [ ] No unexpected pages in "Discovered — currently not indexed" (crawl budget) —
- [ ] No important pages carrying `noindex` —
- [ ] index/noindex directives are intentional (spot-checked, not assumed) —

## 3. Canonicalization & duplicates
- [ ] Each page self-canonicals (or canonicals correctly) —
- [ ] Google's chosen canonical matches declared canonical (URL Inspection) —
- [ ] No conflicting signals (canonical + noindex + sitemap inclusion) —
- [ ] HTTP→HTTPS and www/non-www consolidated to one canonical host —

## 4. HTTPS & security
- [ ] Valid, non-expired SSL on all pages —
- [ ] No mixed-content warnings —
- [ ] HTTP redirects to HTTPS (single hop) —

## 5. Site speed / Core Web Vitals *(hand off to core-web-vitals)*
- [ ] GSC CWV: count of Poor / Needs-Improvement URLs by template —
- [ ] LCP / INP / CLS field data captured for key templates —

## 6. Mobile *(hand off to mobile-seo)*
- [ ] Mobile-friendly (no GSC mobile usability errors) —
- [ ] Content parity: mobile shows the same content as desktop —
- [ ] No intrusive interstitials on entry —

## 7. Structured data *(hand off to schema-markup)*
- [ ] Expected schema present per template type —
- [ ] No errors in GSC Enhancements / Rich Results Test —

## 8. International *(if applicable — hand off to international-seo)*
- [ ] hreflang present, bidirectional, self-referential, valid codes —
- [ ] x-default present —

## 9. Redirects & errors
- [ ] No 301 chains (old → interim → new) —
- [ ] Soft-404s identified and fixed —
- [ ] Important 404s redirected to the best match —

## Scoring summary
| Area | Pass | Fail | Top severity |
|---|---|---|---|
| Crawlability | | | |
| Indexation | | | |
| Canonicalization | | | |
| HTTPS | | | |
| Speed / CWV | | | |
| Mobile | | | |
| Structured data | | | |
| International | | | |
| Redirects | | | |

**Critical issues (fix in 30 days):**
1.

**High priority (60 days):**
1.

**Quick wins (<2 hrs each):**
1.
