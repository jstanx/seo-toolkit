#!/usr/bin/env python3
"""
Quick technical SEO health checker.

Checks: HTTPS redirect, robots.txt access, sitemap.xml, response headers,
and canonical tag presence on the homepage.

Usage:
    python3 technical_health_check.py --url https://example.com

Requirements:
    pip install requests
"""

import argparse
import sys
from urllib.parse import urlparse, urljoin

try:
    import requests
except ImportError:
    sys.exit("requests is required: pip install requests")

TIMEOUT = 10
HEADERS = {"User-Agent": "SEOToolkit-HealthCheck/0.1 (site audit)"}


def check(label, passed, detail=""):
    status = "PASS" if passed else "FAIL"
    line = f"  [{status}] {label}"
    if detail:
        line += f" — {detail}"
    print(line)
    return passed


def run_checks(base_url):
    parsed = urlparse(base_url)
    domain = f"{parsed.scheme}://{parsed.netloc}"

    print(f"\nTechnical health check: {base_url}\n{'='*60}")

    results = []

    # HTTPS
    results.append(check("HTTPS", parsed.scheme == "https",
        "Site is on HTTPS" if parsed.scheme == "https" else "Site is HTTP — not HTTPS"))

    # HTTP → HTTPS redirect
    try:
        http_url = base_url.replace("https://", "http://")
        resp = requests.get(http_url, allow_redirects=True, timeout=TIMEOUT, headers=HEADERS)
        final = resp.url
        redirected_to_https = final.startswith("https://")
        results.append(check("HTTP → HTTPS redirect", redirected_to_https,
            f"Redirects to {final}" if redirected_to_https else f"Does not redirect to HTTPS (lands on {final})"))
    except Exception as e:
        results.append(check("HTTP → HTTPS redirect", False, f"Error: {e}"))

    # Homepage 200
    try:
        resp = requests.get(base_url, timeout=TIMEOUT, headers=HEADERS)
        ok = resp.status_code == 200
        results.append(check(f"Homepage returns 200", ok, f"Status: {resp.status_code}"))

        # X-Robots-Tag
        xrt = resp.headers.get("X-Robots-Tag", "")
        has_noindex = "noindex" in xrt.lower()
        results.append(check("No X-Robots-Tag: noindex on homepage", not has_noindex,
            f"Header value: {xrt}" if xrt else "Header not present (good)"))

        # Canonical tag
        html = resp.text
        has_canonical = 'rel="canonical"' in html or "rel='canonical'" in html
        results.append(check("Canonical tag present on homepage", has_canonical,
            "Found <link rel=\"canonical\">" if has_canonical else "No canonical tag found"))

        # Meta noindex
        has_meta_noindex = 'content="noindex"' in html.lower() or "content='noindex'" in html.lower()
        results.append(check("No meta noindex on homepage", not has_meta_noindex,
            "Meta noindex detected — homepage may not be indexed" if has_meta_noindex else "Clean"))

    except Exception as e:
        results.append(check("Homepage request", False, f"Error: {e}"))

    # robots.txt
    robots_url = urljoin(domain, "/robots.txt")
    try:
        resp = requests.get(robots_url, timeout=TIMEOUT, headers=HEADERS)
        ok = resp.status_code == 200 and len(resp.text) > 0
        results.append(check("robots.txt accessible", ok, f"Status: {resp.status_code}"))
        if ok:
            disallows_root = "Disallow: /" in resp.text and "Allow: /" not in resp.text
            results.append(check("robots.txt does not block entire site", not disallows_root,
                "WARNING: Disallow: / without Allow: / found" if disallows_root else "No full-site block found"))
    except Exception as e:
        results.append(check("robots.txt accessible", False, f"Error: {e}"))

    # sitemap.xml
    sitemap_url = urljoin(domain, "/sitemap.xml")
    try:
        resp = requests.get(sitemap_url, timeout=TIMEOUT, headers=HEADERS)
        ok = resp.status_code == 200 and ("<urlset" in resp.text or "<sitemapindex" in resp.text)
        results.append(check("sitemap.xml accessible", ok,
            f"Status: {resp.status_code}" + (" — valid sitemap XML" if ok else " — not a valid sitemap")))
    except Exception as e:
        results.append(check("sitemap.xml accessible", False, f"Error: {e}"))

    # Summary
    passed = sum(results)
    total = len(results)
    print(f"\n{'='*60}")
    print(f"Result: {passed}/{total} checks passed")
    if passed < total:
        print("Review FAIL items above. Use Screaming Frog or Semrush for a full technical audit.")
    else:
        print("Basic technical indicators look clean. Run a full crawl audit for deeper checks.")


def main():
    parser = argparse.ArgumentParser(description="Quick technical SEO health check.")
    parser.add_argument("--url", required=True, help="Full site URL, e.g. https://example.com")
    args = parser.parse_args()

    url = args.url.rstrip("/")
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    run_checks(url)


if __name__ == "__main__":
    main()
