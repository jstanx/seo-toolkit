#!/usr/bin/env python3
"""
Validate the hreflang cluster declared on a page.

Fetches a URL (or reads a local HTML file), extracts its hreflang alternate links, and
checks the things that most commonly break hreflang: invalid language/region codes,
a missing self-reference, a missing x-default, and duplicate hreflang values. It also
reminds you to verify return tags (which require checking every alternate page).

Usage:
    python3 hreflang_validator.py --url https://example.com/en-us/page/
    python3 hreflang_validator.py --file page.html --self https://example.com/en-us/page/

Requirements:
    Python 3 (standard library only).

Note:
    This validates one page's declared cluster. True bidirectional ("return tag")
    validation requires fetching every alternate URL and confirming each points back —
    run this on each alternate, or use a crawler, to confirm symmetry.
"""

import argparse
import re
import sys
import urllib.request
from html.parser import HTMLParser

# ISO 639-1 language codes (common subset) + 'x-default'
ISO_639_1 = {
    "aa","ab","af","am","ar","as","az","be","bg","bn","bs","ca","cs","cy","da","de","el",
    "en","eo","es","et","eu","fa","fi","fr","ga","gl","gu","he","hi","hr","hu","hy","id",
    "is","it","ja","ka","kk","km","kn","ko","ku","ky","lt","lv","mk","ml","mn","mr","ms",
    "mt","my","nb","ne","nl","nn","no","pa","pl","ps","pt","ro","ru","si","sk","sl","sq",
    "sr","sv","sw","ta","te","th","tl","tr","uk","ur","uz","vi","zh","zu",
}
# ISO 3166-1 alpha-2 (common subset)
ISO_3166 = {
    "AE","AR","AT","AU","BE","BR","CA","CH","CL","CN","CO","CZ","DE","DK","EG","ES","FI",
    "FR","GB","GR","HK","HU","ID","IE","IL","IN","IT","JP","KR","MX","MY","NL","NO","NZ",
    "PH","PL","PT","RO","RU","SA","SE","SG","TH","TR","TW","UA","US","VN","ZA",
}


class _Hreflang(HTMLParser):
    def __init__(self):
        super().__init__()
        self.alts = []  # (hreflang, href)

    def handle_starttag(self, tag, attrs):
        if tag != "link":
            return
        a = dict(attrs)
        if a.get("rel", "").lower() == "alternate" and "hreflang" in a:
            self.alts.append((a.get("hreflang", "").strip(), a.get("href", "").strip()))


def code_valid(code):
    if code.lower() == "x-default":
        return True
    parts = code.split("-")
    if parts[0].lower() not in ISO_639_1:
        return False
    if len(parts) == 2 and parts[1].upper() not in ISO_3166:
        return False
    if len(parts) > 2:
        return False
    return True


def main():
    ap = argparse.ArgumentParser(description="Validate a page's hreflang cluster.")
    ap.add_argument("--url", help="page URL to fetch and check")
    ap.add_argument("--file", help="local HTML file to check instead of a URL")
    ap.add_argument("--self", dest="self_url",
                    help="the page's own canonical URL (to verify self-reference); "
                         "defaults to --url")
    args = ap.parse_args()

    if not args.url and not args.file:
        sys.exit("provide --url or --file")

    if args.file:
        html = open(args.file, encoding="utf-8", errors="replace").read()
        self_url = args.self_url
    else:
        try:
            req = urllib.request.Request(args.url, headers={"User-Agent": "hreflang-validator/0.1"})
            with urllib.request.urlopen(req, timeout=20) as r:
                html = r.read().decode("utf-8", "replace")
        except Exception as e:
            sys.exit(f"could not fetch {args.url}: {e}")
        self_url = args.self_url or args.url

    parser = _Hreflang()
    parser.feed(html)
    alts = parser.alts

    print(f"=== hreflang check: {self_url or '(no self URL given)'} ===")
    if not alts:
        print("No hreflang alternate links found. If this page targets multiple "
              "languages/regions, that's the problem.")
        return

    print(f"Found {len(alts)} hreflang alternate(s):\n")
    errors, warnings = [], []
    seen = {}
    has_xdefault = False
    has_self = False

    for code, href in alts:
        flag = ""
        if not code_valid(code):
            errors.append(f"invalid hreflang code: '{code}' ({href})")
            flag = "  <- INVALID CODE"
        if code.lower() == "x-default":
            has_xdefault = True
        if code in seen:
            errors.append(f"duplicate hreflang '{code}' -> {href} and {seen[code]}")
            flag += "  <- DUPLICATE"
        seen[code] = href
        if self_url and href.rstrip("/") == self_url.rstrip("/"):
            has_self = True
        print(f"  {code:<10} {href}{flag}")

    print()
    if self_url and not has_self:
        errors.append("no self-referential hreflang (the page must list its own URL)")
    if not has_xdefault:
        warnings.append("no x-default hreflang (recommended fallback for unmatched users)")

    if errors:
        print("ERRORS:")
        for e in errors:
            print(f"  - {e}")
    if warnings:
        print("WARNINGS:")
        for w in warnings:
            print(f"  - {w}")
    if not errors and not warnings:
        print("Declared cluster looks valid on this page.")
    print("\nNext: run this on each alternate URL to confirm every page points back "
          "(bidirectional return tags). Missing return tags void the whole set.")


if __name__ == "__main__":
    main()
