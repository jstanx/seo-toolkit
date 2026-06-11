#!/usr/bin/env python3
"""
XML sitemap validator.

Fetches a sitemap (or sitemap index), extracts its URLs, and checks a sample of them for
the most common sitemap hygiene problems: URLs that redirect, return 4xx/5xx, or carry a
noindex directive. A clean sitemap should contain only indexable, canonical, 200-status
URLs — anything else wastes crawl budget and sends mixed signals.

Usage:
    python3 sitemap_validator.py --url https://example.com/sitemap.xml
    python3 sitemap_validator.py --url https://example.com/sitemap_index.xml --sample 100

Requirements:
    Python 3 (standard library only). Checks make live HTTP requests; use --sample to
    limit how many URLs are fetched on large sitemaps.
"""

import argparse
import random
import re
import sys
import urllib.request
import urllib.error

UA = {"User-Agent": "sitemap-validator/0.1"}
LOC_RE = re.compile(r"<loc>\s*([^<\s]+)\s*</loc>", re.I)
SITEMAP_RE = re.compile(r"<sitemap>.*?<loc>\s*([^<\s]+)\s*</loc>.*?</sitemap>", re.I | re.S)


def fetch(url, decode=True):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=25) as r:
        data = r.read()
        return data.decode("utf-8", "replace") if decode else data


def collect_urls(sitemap_url):
    """Return all <loc> page URLs, expanding a sitemap index one level."""
    xml = fetch(sitemap_url)
    children = SITEMAP_RE.findall(xml)
    if children:  # it's an index
        urls = []
        for child in children:
            try:
                urls += [u for u in LOC_RE.findall(fetch(child))]
            except Exception as e:
                print(f"  (could not fetch child sitemap {child}: {e})", file=sys.stderr)
        # remove the child sitemap locs themselves
        return [u for u in urls if u not in children]
    return LOC_RE.findall(xml)


def check_url(url):
    """Return list of issues for a single URL."""
    issues = []
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=20) as r:
            final = r.geturl()
            status = r.status
            xrobots = r.headers.get("X-Robots-Tag", "")
            body = r.read(200000).decode("utf-8", "replace")
        if status >= 400:
            issues.append(f"status {status}")
        if final.rstrip("/") != url.rstrip("/"):
            issues.append(f"redirects -> {final}")
        if "noindex" in xrobots.lower():
            issues.append("X-Robots-Tag: noindex")
        if re.search(r'<meta[^>]+name=["\']robots["\'][^>]+noindex', body, re.I):
            issues.append("meta robots noindex")
    except urllib.error.HTTPError as e:
        issues.append(f"status {e.code}")
    except Exception as e:
        issues.append(f"error {e}")
    return issues


def main():
    ap = argparse.ArgumentParser(description="Validate an XML sitemap's URLs.")
    ap.add_argument("--url", required=True, help="sitemap.xml or sitemap index URL")
    ap.add_argument("--sample", type=int, default=50,
                    help="max URLs to fetch-check (default 50; 0 = all)")
    args = ap.parse_args()

    try:
        urls = collect_urls(args.url)
    except Exception as e:
        sys.exit(f"could not read sitemap: {e}")

    if not urls:
        sys.exit("No <loc> URLs found — is this a valid sitemap?")

    total = len(urls)
    check = urls if args.sample in (0, None) or args.sample >= total \
        else random.sample(urls, args.sample)

    print(f"=== Sitemap validation: {args.url} ===")
    print(f"URLs in sitemap: {total}  |  checking: {len(check)}\n")

    flagged = 0
    for url in check:
        issues = check_url(url)
        if issues:
            flagged += 1
            print(f"[!] {url}\n    {', '.join(issues)}")

    print(f"\n{len(check) - flagged} clean, {flagged} flagged (of {len(check)} checked).")
    if flagged:
        print("Fix: a sitemap should list only indexable, canonical, 200-status URLs. "
              "Remove redirected, error, and noindexed URLs.")


if __name__ == "__main__":
    main()
