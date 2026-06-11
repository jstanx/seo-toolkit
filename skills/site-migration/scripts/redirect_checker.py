#!/usr/bin/env python3
"""
Redirect chain & loop checker for site migrations.

Follows the redirect hops for each URL manually (without auto-following) and reports the
full chain, flagging redirect chains (more than one hop), loops, 4xx/5xx endpoints, and
302s used where a 301 is expected. Feed it the "old URL" column of a redirect map after
launch to confirm every old URL lands on its destination in a single hop.

Usage:
    python3 redirect_checker.py --url https://example.com/old-page
    python3 redirect_checker.py --file old_urls.txt          # one URL per line
    python3 redirect_checker.py --file old_urls.txt --max-hops 5

Requirements:
    Python 3 (standard library only).
"""

import argparse
import sys
import urllib.request
import urllib.error


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None  # don't auto-follow; we want to see each hop


OPENER = urllib.request.build_opener(_NoRedirect)
OPENER.addheaders = [("User-Agent", "redirect-checker/0.1")]


def one_hop(url):
    """Return (status, location_or_None)."""
    try:
        resp = OPENER.open(url, timeout=20)
        return resp.status, None
    except urllib.error.HTTPError as e:
        loc = e.headers.get("Location") if 300 <= e.code < 400 else None
        if loc and loc.startswith("/"):
            from urllib.parse import urljoin
            loc = urljoin(url, loc)
        return e.code, loc
    except Exception as e:
        return f"ERR({e})", None


def trace(url, max_hops):
    chain = [url]
    statuses = []
    seen = set()
    cur = url
    for _ in range(max_hops + 1):
        status, loc = one_hop(cur)
        statuses.append(status)
        if not loc:
            return chain, statuses, None
        if loc in seen:
            chain.append(loc)
            return chain, statuses, "loop"
        seen.add(loc)
        chain.append(loc)
        cur = loc
    return chain, statuses, "too-many-hops"


def main():
    ap = argparse.ArgumentParser(description="Check redirect chains and loops.")
    ap.add_argument("--url", help="single URL to check")
    ap.add_argument("--file", help="file with one URL per line")
    ap.add_argument("--max-hops", type=int, default=5)
    args = ap.parse_args()

    urls = []
    if args.url:
        urls.append(args.url)
    if args.file:
        urls += [l.strip() for l in open(args.file) if l.strip() and not l.startswith("#")]
    if not urls:
        sys.exit("provide --url or --file")

    clean, flagged = 0, 0
    for url in urls:
        chain, statuses, problem = trace(url, args.max_hops)
        hops = len(chain) - 1
        issues = []
        if problem == "loop":
            issues.append("REDIRECT LOOP")
        elif problem == "too-many-hops":
            issues.append(f"more than {args.max_hops} hops")
        elif hops > 1:
            issues.append(f"CHAIN ({hops} hops — collapse to 1)")
        if any(str(s).startswith("30") and s != 301 for s in statuses[:-1]):
            issues.append("non-301 redirect in chain")
        last = statuses[-1]
        if isinstance(last, int) and last >= 400:
            issues.append(f"endpoint {last}")

        if issues:
            flagged += 1
            print(f"[!] {url}")
            print(f"    {' -> '.join(f'{c} ({s})' for c, s in zip(chain, statuses + ['']))}".rstrip())
            print(f"    issues: {', '.join(issues)}")
        else:
            clean += 1
            dest = chain[-1] if hops else "(200, no redirect)"
            print(f"[ok] {url}  ->  {dest}")

    print(f"\n{clean} clean, {flagged} flagged, {len(urls)} total.")
    if flagged:
        print("Fix: every old URL should 301 directly to its final destination in one hop.")


if __name__ == "__main__":
    main()
