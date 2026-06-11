#!/usr/bin/env python3
"""
Server log analyzer for crawl budget analysis.

Parses an Apache/Nginx "combined" access log, filters to a search-engine bot, and
reports where that bot spends its crawl budget: top crawled URL groups, HTTP status
distribution, and the busiest individual URLs. Use it to find crawl waste — bots
hammering faceted URLs, parameters, redirects, or 404s instead of money pages.

Usage:
    python3 log_analyzer.py --log access.log
    python3 log_analyzer.py --log access.log --bot Googlebot
    python3 log_analyzer.py --log access.log --bot bingbot --top 30

Requirements:
    Python 3 (standard library only).

Notes:
    "URL group" collapses each path to its first two segments and strips the query
    string (so /shop/shoes/nike-air and /shop/shoes/adidas both count under
    /shop/shoes). This surfaces which sections of the site consume crawl budget.
"""

import argparse
import re
import sys
from collections import Counter, defaultdict

# Apache/Nginx combined log format:
# host - - [time] "METHOD /path HTTP/1.1" status bytes "referer" "user-agent"
LINE_RE = re.compile(
    r'(?P<host>\S+)\s+\S+\s+\S+\s+\[(?P<time>[^\]]+)\]\s+'
    r'"(?P<method>\S+)\s+(?P<path>\S+)\s+[^"]*"\s+'
    r'(?P<status>\d{3})\s+(?P<bytes>\S+)\s+'
    r'"(?P<referer>[^"]*)"\s+"(?P<ua>[^"]*)"'
)


def url_group(path):
    """Collapse a path to its first two segments, query stripped."""
    path = path.split("?", 1)[0]
    segments = [s for s in path.split("/") if s]
    if not segments:
        return "/"
    if len(segments) == 1:
        return "/" + segments[0]
    return "/" + "/".join(segments[:2])


def has_query(path):
    return "?" in path


def main():
    ap = argparse.ArgumentParser(description="Analyze crawl budget from server access logs.")
    ap.add_argument("--log", required=True, help="path to the access log file")
    ap.add_argument("--bot", default="Googlebot",
                    help="user-agent substring to filter on (default: Googlebot)")
    ap.add_argument("--top", type=int, default=20, help="how many rows to show (default: 20)")
    args = ap.parse_args()

    bot = args.bot.lower()
    total_lines = 0
    bot_hits = 0
    groups = Counter()
    statuses = Counter()
    urls = Counter()
    query_hits = 0
    group_status = defaultdict(Counter)

    try:
        f = open(args.log, "r", encoding="utf-8", errors="replace")
    except OSError as e:
        sys.exit(f"could not open log: {e}")

    with f:
        for line in f:
            total_lines += 1
            m = LINE_RE.search(line)
            if not m:
                continue
            if bot not in m.group("ua").lower():
                continue
            bot_hits += 1
            path = m.group("path")
            status = m.group("status")
            g = url_group(path)
            groups[g] += 1
            statuses[status] += 1
            urls[path] += 1
            group_status[g][status[0] + "xx"] += 1
            if has_query(path):
                query_hits += 1

    if bot_hits == 0:
        print(f"No requests from user-agent containing '{args.bot}' found in {args.log}.")
        print(f"Parsed {total_lines} lines. Check the --bot value or the log format.")
        return

    print(f"=== Crawl budget report: {args.bot} ===")
    print(f"Log lines parsed:      {total_lines}")
    print(f"{args.bot} requests:   {bot_hits}")
    pct = 100.0 * query_hits / bot_hits
    print(f"Requests with query strings: {query_hits} ({pct:.1f}%)  "
          f"<- high % often means crawl waste on parameters/facets")
    print()

    print("--- HTTP status distribution ---")
    for status, count in statuses.most_common():
        share = 100.0 * count / bot_hits
        flag = ""
        if status.startswith("3"):
            flag = "  (redirects — wasted crawl if chained)"
        elif status.startswith("4"):
            flag = "  (errors — wasted crawl)"
        elif status.startswith("5"):
            flag = "  (server errors — investigate)"
        print(f"  {status}: {count:>7}  ({share:4.1f}%){flag}")
    print()

    print(f"--- Top {args.top} crawled URL groups (where budget goes) ---")
    for group, count in groups.most_common(args.top):
        share = 100.0 * count / bot_hits
        mix = group_status[group]
        mix_str = ", ".join(f"{k}:{v}" for k, v in sorted(mix.items()))
        print(f"  {count:>7} ({share:4.1f}%)  {group:<40} [{mix_str}]")
    print()

    print(f"--- Top {args.top} individual URLs ---")
    for url, count in urls.most_common(args.top):
        print(f"  {count:>7}  {url}")
    print()

    print("Next steps: groups with mostly 3xx/4xx, or high query-string share, are crawl"
          " waste. Apply the faceted-navigation and robots.txt guidance in the skill.")


if __name__ == "__main__":
    main()
