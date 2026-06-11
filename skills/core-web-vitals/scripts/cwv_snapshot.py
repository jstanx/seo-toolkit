#!/usr/bin/env python3
"""
Core Web Vitals field-data snapshot via the PageSpeed Insights API.

Pulls real-user (CrUX) field data for a URL — LCP, INP, CLS, FCP, TTFB — plus the
lab Lighthouse performance score, and prints each metric against Google's
Good/Needs-Improvement/Poor thresholds. Field data reflects what real Chrome users
experience and is what Google uses for ranking; lab data is for diagnosis.

Usage:
    python3 cwv_snapshot.py --url https://example.com/page
    python3 cwv_snapshot.py --url https://example.com/page --strategy desktop
    python3 cwv_snapshot.py --url https://example.com/page --key YOUR_PSI_API_KEY

Requirements:
    Python 3 (standard library only). A PSI API key is optional for light use but
    recommended to avoid rate limits: https://developers.google.com/speed/docs/insights/v5/get-started

Note:
    Always pair this with Chrome DevTools / Lighthouse for fix-level diagnosis. CrUX
    field data is a 28-day rolling average and lags changes by weeks.
"""

import argparse
import json
import sys
import urllib.parse
import urllib.request

PSI_ENDPOINT = "https://www.googleapis.com/pagespeedonline/v5/runPagespeed"

# (good_max, needs_improvement_max) in the metric's native unit
THRESHOLDS = {
    "LARGEST_CONTENTFUL_PAINT_MS": (2500, 4000, "ms", "LCP"),
    "INTERACTION_TO_NEXT_PAINT": (200, 500, "ms", "INP"),
    "CUMULATIVE_LAYOUT_SHIFT_SCORE": (0.10, 0.25, "", "CLS"),
    "FIRST_CONTENTFUL_PAINT_MS": (1800, 3000, "ms", "FCP"),
    "EXPERIMENTAL_TIME_TO_FIRST_BYTE": (800, 1800, "ms", "TTFB"),
}


def rate(value, good, ni):
    if value <= good:
        return "GOOD"
    if value <= ni:
        return "NEEDS IMPROVEMENT"
    return "POOR"


def fmt(value, unit, key):
    if key == "CUMULATIVE_LAYOUT_SHIFT_SCORE":
        return f"{value:.3f}"
    return f"{value:.0f}{unit}"


def main():
    ap = argparse.ArgumentParser(description="Core Web Vitals snapshot via PageSpeed Insights.")
    ap.add_argument("--url", required=True, help="page URL to test")
    ap.add_argument("--strategy", default="mobile", choices=["mobile", "desktop"],
                    help="form factor (default: mobile — matches mobile-first indexing)")
    ap.add_argument("--key", default=None, help="PageSpeed Insights API key (optional)")
    args = ap.parse_args()

    params = {"url": args.url, "strategy": args.strategy, "category": "performance"}
    if args.key:
        params["key"] = args.key
    query = urllib.parse.urlencode(params)
    request_url = f"{PSI_ENDPOINT}?{query}"

    try:
        with urllib.request.urlopen(request_url, timeout=60) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        sys.exit(f"PSI API error {e.code}: {body[:300]}")
    except Exception as e:
        sys.exit(f"request failed: {e}")

    print(f"=== Core Web Vitals: {args.url} ({args.strategy}) ===\n")

    field = data.get("loadingExperience", {})
    metrics = field.get("metrics", {})
    overall = field.get("overall_category")

    if not metrics:
        print("No CrUX field data available for this URL (not enough real-user traffic).")
        print("Falling back to lab data only.\n")
    else:
        print(f"Field data (real users, CrUX 28-day) — overall: {overall}")
        for key, (good, ni, unit, label) in THRESHOLDS.items():
            m = metrics.get(key)
            if not m:
                continue
            p75 = m.get("percentile")
            if p75 is None:
                continue
            value = p75 / 1000.0 if key == "CUMULATIVE_LAYOUT_SHIFT_SCORE" else p75
            verdict = rate(value, good, ni)
            print(f"  {label:<5} {fmt(value, unit, key):>8}   [{verdict}]"
                  f"   (good <= {fmt(good, unit, key)})")
        print()

    lighthouse = data.get("lighthouseResult", {})
    score = lighthouse.get("categories", {}).get("performance", {}).get("score")
    if score is not None:
        print(f"Lab data (Lighthouse, single run) — performance score: {int(score * 100)}/100")
        print("  (lab is for diagnosis; field data above is what Google ranks on)")

    print("\nNext: for any POOR/NEEDS IMPROVEMENT metric, open Chrome DevTools and follow"
          " the metric-specific fix order in the skill.")


if __name__ == "__main__":
    main()
