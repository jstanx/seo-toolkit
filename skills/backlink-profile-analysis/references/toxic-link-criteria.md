# Toxic Link Criteria & Disavow Guide

How to decide whether a backlink is genuinely harmful — and the much more common mistake of
over-disavowing healthy links. Google ignores most low-quality links automatically, so the
bar for disavowing should be high and evidence-based.

## The default: do nothing
Most low-DR, off-topic, or odd-looking links are simply **ignored** by Google, not counted
against you. Disavowing a link that Google already ignores gains nothing; disavowing a
*healthy* link actively removes equity. When unsure, leave it.

## Disavow only with clear evidence
Disavow a domain when **at least one** of these is true and you can point to the evidence:
- It is part of an identified **link scheme / PBN** (footprint: same template, interlinked
  network, keyword-anchor links to many unrelated sites).
- The page has **zero real organic traffic** *and* hundreds of outbound links to unrelated
  sites (link farm).
- The link was **bought or exchanged** and is not marked `sponsored`/`nofollow` (your own
  agency history reveals this).
- A **hacked/scraper site** injected the link (sudden spike of links from a compromised or
  content-scraping domain).
- It targets you in a **negative-SEO attack** — a sudden flood of spammy, keyword-anchored
  links you did not build.

## Not reasons to disavow
- Low DR/DA alone.
- A single off-topic but real site.
- A nofollow link (it already passes no equity).
- A directory you don't love but that real users use.
- "It looks spammy" without traffic/footprint evidence.

## Anchor-text risk signals (investigate, don't auto-disavow)
- Exact-match commercial anchors well above a small share of the profile.
- Many exact-match anchors pointing to one money page.
- "buy X cheap" / "best X" anchor patterns from unrelated domains.
Trace these to the linking domains; disavow only the ones that also meet a criterion above.

## Disavow file format
```
# Disavow for example.com — updated [date]
# Scheme: identified PBN cluster
domain:spamnetwork1.com
domain:spamnetwork2.net
# Hacked page (domain otherwise fine — page-level only)
https://legit-but-hacked.com/injected-links/
```
- Use `domain:` to disavow all links from a domain.
- Use page-level only when most of a domain's links are fine.
- Document a reason for every entry; review the file quarterly.

## Process
1. Pull links from 2+ tools + GSC (indexes differ).
2. Flag candidates; **manually verify** each flagged domain (don't trust an automated
   "toxic score" as a verdict).
3. Disavow only verified, criterion-meeting domains.
4. Re-check after a few weeks; never disavow in bulk on a hunch.
