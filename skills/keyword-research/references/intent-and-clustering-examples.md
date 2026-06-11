# Search Intent & Clustering — Worked Examples

A companion to the `keyword-research` workflow: how to read intent from a keyword (and the
live SERP), and how to group keywords into clusters that each map to one page. Getting this
right is what prevents thin pages and keyword cannibalization.

## The four intents (with signals and page fit)

| Intent | The user wants to… | Signal words | Right page type |
|---|---|---|---|
| **Informational** | learn something | how, what, why, guide, ideas, tutorial, examples | Article, guide, FAQ |
| **Commercial investigation** | compare before buying | best, top, review, vs, alternatives, comparison | Listicle, comparison, review |
| **Transactional** | act / buy now | buy, price, pricing, near me, discount, free trial, hire | Product, pricing, signup, local |
| **Navigational** | reach a specific site/page | brand names, product names, "login", "[brand] pricing" | Brand/product/home page |

**Always confirm against the live SERP.** The keyword suggests intent; the SERP proves it. If
"project management software" returns comparison listicles (not product pages), the dominant
intent is commercial investigation — build for that, even though the term *sounds*
transactional.

## Worked intent reads

- `email marketing` → ambiguous head term; SERP shows guides + tool lists → **mixed, lean
  informational/commercial**. Target with a pillar guide, not a product page.
- `best email marketing software for small business` → **commercial investigation**. Listicle
  or comparison.
- `mailchimp vs constant contact` → **commercial investigation (decision stage)**. Head-to-head
  comparison.
- `mailchimp pricing` → **navigational/transactional**. Your own pricing page (if you're
  Mailchimp) or a "Mailchimp pricing explained" page (if you're a third party).
- `how to write a welcome email` → **informational**. How-to with examples.

## Clustering: one cluster → one page

A cluster is the set of keywords a single page can satisfy. If two terms would be answered by
the *same* page with the *same* intent, they belong together — don't build two pages.

**Cluster example — "welcome email" topic:**

| Keyword | Volume* | Intent | Cluster decision |
|---|---|---|---|
| how to write a welcome email | 2,400 | info | **Primary** → one guide |
| welcome email examples | 1,900 | info | same page (section: examples) |
| welcome email subject lines | 880 | info | same page (section: subject lines) |
| welcome email template | 1,300 | info/transactional | borderline → its own template page if download intent dominates |
| best welcome email software | 320 | commercial | **separate** page (different intent) |

\* Vendor estimates — compare relatively, never promise an outcome from them.

**Rule of thumb:** same dominant intent + same SERP results ranking for both terms → one page.
Different intent or clearly different SERPs → separate pages.

## Cannibalization check

After clustering, scan for terms where **more than one of your own URLs** would target the
same intent. Two pages competing for "welcome email examples" split signals and confuse
Google about which to rank. Fix before publishing: merge, re-map, or differentiate the angle.

## Prioritization scorecard (apply per cluster)

| Factor | Weight | Score 1–5 |
|---|---|---|
| Business value (revenue/lead potential if it ranks) | High | |
| Achievability (difficulty vs. your authority) | High | |
| Demand (relative volume across the cluster) | Medium | |
| Intent fit (does your page type match the SERP?) | Medium | |

Sort by total. Attack high-value, achievable clusters first; park high-difficulty head terms
until authority catches up.
