# Changelog & Versions

The central record of what's in this toolkit, at what version, and what changed in each
release. Versions follow **semantic versioning** (MAJOR.MINOR.PATCH). Each release section
gets its date when it is published.

## Versioning policy

- **MAJOR** — breaking changes: structural/format changes, or removing/renaming a skill,
  agent, or tool.
- **MINOR** — new skills, agents, tools, or material content additions (backwards-compatible).
- **PATCH** — fixes, clarifications, and small edits.

Each skill also carries its own version in its `SKILL.md` frontmatter (`metadata.version`);
the tables below mirror those. When you change a component, bump it here **and** in its
frontmatter, and add a line to the relevant release below.

## Component versions

### Skills (47)

| Skill | Version |
|---|---|
| algorithm-update-response | 0.1.0 |
| backlink-profile-analysis | 0.1.0 |
| content-audit-refresh | 0.1.0 |
| content-briefs | 0.1.0 |
| content-strategy | 0.1.0 |
| core-web-vitals | 0.1.0 |
| crawl-budget-management | 0.1.0 |
| digital-pr-seo | 0.1.0 |
| ecommerce-seo | 0.1.0 |
| eeat-optimization | 0.1.0 |
| enterprise-seo | 0.1.0 |
| entity-seo | 0.1.0 |
| faceted-navigation | 0.1.0 |
| featured-snippet-optimization | 0.1.0 |
| google-business-profile | 0.1.0 |
| google-discover | 0.1.0 |
| image-seo | 0.1.0 |
| indexation-control | 0.1.0 |
| internal-linking | 0.1.0 |
| international-seo | 0.1.0 |
| javascript-seo | 0.1.0 |
| keyword-cannibalization | 0.1.0 |
| keyword-research | 0.1.0 |
| link-building-strategy | 0.1.0 |
| link-outreach | 0.1.0 |
| local-citations-reviews | 0.1.0 |
| local-seo-foundation | 0.1.0 |
| mobile-seo | 0.1.0 |
| news-publisher-seo | 0.1.0 |
| on-page-optimization | 0.1.0 |
| product-page-seo | 0.1.0 |
| programmatic-seo | 0.1.0 |
| redirects-and-status-codes | 0.1.0 |
| schema-markup | 0.1.0 |
| search-console-mastery | 0.1.0 |
| seo-competitive-analysis | 0.1.0 |
| seo-content-writing | 0.1.0 |
| seo-experimentation | 0.1.0 |
| seo-foundation | 0.1.0 |
| seo-reporting-roi | 0.1.0 |
| seo-tracking-setup | 0.1.0 |
| serp-analysis | 0.1.0 |
| site-architecture | 0.1.0 |
| site-migration | 0.1.0 |
| technical-seo-audit | 0.1.0 |
| topical-authority | 0.1.0 |
| video-seo | 0.1.0 |

### Agents (9)

| Agent | Version |
|---|---|
| content-planner | 0.1.0 |
| ecommerce-seo-agent | 0.1.0 |
| link-builder | 0.1.0 |
| local-seo-manager | 0.1.0 |
| performance-analyst | 0.1.0 |
| recovery-specialist | 0.1.0 |
| seo-auditor | 0.1.0 |
| seo-strategist | 0.1.0 |
| technical-fixer | 0.1.0 |

### Tools (8)

| Tool | Skill | Version |
|---|---|---|
| technical_health_check.py | technical-seo-audit | 0.1.0 |
| log_analyzer.py | crawl-budget-management | 0.1.0 |
| cwv_snapshot.py | core-web-vitals | 0.1.0 |
| generate_schema.py | schema-markup | 0.1.0 |
| hreflang_validator.py | international-seo | 0.1.0 |
| redirect_checker.py | site-migration | 0.1.0 |
| orphan_finder.py | internal-linking | 0.1.0 |
| sitemap_validator.py | technical-seo-audit | 0.1.0 |

### Templates (10)

| Template | Skill | Version |
|---|---|---|
| seo-foundation-template.md | seo-foundation | 0.1.0 |
| keyword-map-template.md | keyword-research | 0.1.0 |
| content-brief-template.md | content-briefs | 0.1.0 |
| audit-worksheet.md | technical-seo-audit | 0.1.0 |
| nap-citation-tracker.md | local-seo-foundation | 0.1.0 |
| monthly-report-template.md | seo-reporting-roi | 0.1.0 |
| content-calendar.md | content-strategy | 0.1.0 |
| redirect-map.md | site-migration | 0.1.0 |
| prospect-tracker.md | link-outreach | 0.1.0 |
| competitive-analysis-worksheet.md | seo-competitive-analysis | 0.1.0 |

### Repo tooling & infra

| File | Version |
|---|---|
| .claude-plugin/marketplace.json | 0.1.0 |

Reference docs in `references/` are unversioned living documents, kept current with the
toolkit as search-engine behavior and best practices change.

## Releases

### 0.1.0 — Initial release

The first public release: a complete, dedicated Search Engine Optimization toolkit.

**Highlights**

- **47 skills** across foundation, strategy & research, technical, on-page & content,
  authority & off-page, semantic & entity, local, ecommerce, specialized, and measurement.
- **9 sub-agents** orchestrating the skills as a loop — diagnose, plan, execute
  (technical / content / authority / local / ecommerce specialists), recover, and measure.
- **8 dependency-free tools** — a technical health checker, a crawl-budget log analyzer,
  a Core Web Vitals snapshot, a JSON-LD schema generator, an hreflang validator, a redirect
  checker, an orphan-page finder, and a sitemap validator.
- **10 fill-in templates and 11 per-skill reference docs** — foundation file, keyword map,
  content brief, audit worksheet, NAP/citation tracker, monthly report, content calendar,
  redirect map, outreach tracker, competitive-analysis worksheet, plus reference catalogs.
- Shared reference library (glossary, ranking factors, E-E-A-T and audit rubrics, schema
  cookbook, Core Web Vitals reference, KPI reference, tools directory).
- Installable `marketplace.json`.
