#!/usr/bin/env python3
"""
Orphan page finder.

Compares a list of all the site's indexable URLs against a crawl's internal-link edges
and reports URLs that receive **zero internal links** (orphans) plus URLs with very few
inlinks. Orphans get no internal PageRank and are hard for crawlers to discover.

Inputs (both CSV, with headers):
  --links   a crawl export of internal links with columns for source and destination
            (e.g., Screaming Frog "All Inlinks": columns 'Source','Destination').
  --urls    a list of all indexable URLs, one per row (column 'Address' or 'url', or
            a plain text file with one URL per line).

Usage:
    python3 orphan_finder.py --links inlinks.csv --urls all_urls.csv
    python3 orphan_finder.py --links inlinks.csv --urls sitemap_urls.txt --thin 2

Requirements:
    Python 3 (standard library only).
"""

import argparse
import csv
import sys
from collections import Counter


def _col(fieldnames, *candidates):
    low = {f.lower().strip(): f for f in fieldnames}
    for c in candidates:
        if c in low:
            return low[c]
    return None


def read_links(path):
    counts = Counter()
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            sys.exit(f"{path}: no header row")
        dest = _col(reader.fieldnames, "destination", "target", "to", "dst")
        if not dest:
            sys.exit(f"{path}: could not find a destination column "
                     f"(have: {reader.fieldnames})")
        for row in reader:
            d = (row.get(dest) or "").strip()
            if d:
                counts[d.rstrip("/")] += 1
    return counts


def read_urls(path):
    urls = []
    if path.lower().endswith((".txt",)):
        urls = [l.strip() for l in open(path, encoding="utf-8") if l.strip()
                and not l.startswith("#")]
        return [u.rstrip("/") for u in urls]
    with open(path, newline="", encoding="utf-8", errors="replace") as f:
        reader = csv.DictReader(f)
        col = _col(reader.fieldnames, "address", "url", "loc")
        if not col:
            sys.exit(f"{path}: could not find a URL column (have: {reader.fieldnames})")
        for row in reader:
            u = (row.get(col) or "").strip()
            if u:
                urls.append(u.rstrip("/"))
    return urls


def main():
    ap = argparse.ArgumentParser(description="Find orphan pages (zero internal inlinks).")
    ap.add_argument("--links", required=True, help="CSV of internal links (source,destination)")
    ap.add_argument("--urls", required=True, help="all indexable URLs (CSV or .txt)")
    ap.add_argument("--thin", type=int, default=1,
                    help="also list pages with inlinks at or below this count (default 1)")
    args = ap.parse_args()

    inlinks = read_links(args.links)
    all_urls = read_urls(args.urls)

    orphans = [u for u in all_urls if inlinks.get(u, 0) == 0]
    thin = [(u, inlinks.get(u, 0)) for u in all_urls
            if 0 < inlinks.get(u, 0) <= args.thin]

    print(f"=== Orphan report ===")
    print(f"Indexable URLs:        {len(all_urls)}")
    print(f"Internal link targets: {len(inlinks)}")
    print(f"Orphans (0 inlinks):   {len(orphans)}\n")

    if orphans:
        print("--- ORPHANS (no internal links point here) ---")
        for u in sorted(orphans):
            print(f"  {u}")
        print()
    if thin:
        print(f"--- THIN (<= {args.thin} inlink) ---")
        for u, n in sorted(thin):
            print(f"  {n}  {u}")
        print()

    if not orphans and not thin:
        print("No orphan or thin-inlink pages found in this URL set.")
    else:
        print("Fix: add contextual links from the most topically relevant pages; for "
              "low-value orphans, consolidate or remove + redirect.")


if __name__ == "__main__":
    main()
