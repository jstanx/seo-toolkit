#!/usr/bin/env python3
"""
Generate and lightly validate JSON-LD structured data for SEO rich results.

Reads a small JSON config and emits a ready-to-paste <script type="application/ld+json">
block, after checking that the fields Google requires for the relevant rich result are
present. Pure standard library.

Usage:
    python3 generate_schema.py --type organization --input org.json
    python3 generate_schema.py --type article --input article.json
    python3 generate_schema.py --type product --sample        # print an example config

Supported types:
    organization, localbusiness, article, product, faqpage, person, breadcrumblist

The config is JSON. Run with --sample to see the expected fields for a type.
See ../../../references/schema-cookbook.md for full guidance.
"""

import argparse
import json
import sys

CONTEXT = "https://schema.org"

# Fields Google needs for the corresponding rich result / entity.
REQUIRED = {
    "organization": ["name", "url"],
    "localbusiness": ["name", "address", "telephone"],
    "article": ["headline", "datePublished", "author"],
    "product": ["name", "offers"],
    "faqpage": ["faqs"],
    "person": ["name"],
    "breadcrumblist": ["items"],
}

SAMPLES = {
    "organization": {
        "name": "Acme Analytics", "url": "https://example.com",
        "logo": "https://example.com/logo.png",
        "sameAs": ["https://www.linkedin.com/company/acme", "https://twitter.com/acme"],
    },
    "localbusiness": {
        "name": "Acme Plumbing", "telephone": "+1-555-555-5555",
        "url": "https://example.com",
        "address": {"streetAddress": "123 Main St", "addressLocality": "Austin",
                    "addressRegion": "TX", "postalCode": "78701", "addressCountry": "US"},
    },
    "article": {
        "headline": "How to Make Cold Brew Coffee",
        "datePublished": "2026-05-15", "dateModified": "2026-06-01",
        "author": {"name": "Jane Doe", "url": "https://example.com/authors/jane"},
        "image": "https://example.com/cold-brew.webp",
    },
    "product": {
        "name": "Nike Pegasus 40", "sku": "NK-PEG40",
        "image": "https://example.com/pegasus.webp",
        "brand": "Nike",
        "offers": {"price": "130.00", "priceCurrency": "USD", "availability": "InStock"},
        "aggregateRating": {"ratingValue": "4.7", "reviewCount": "1243"},
    },
    "faqpage": {
        "faqs": [
            {"question": "How much does it cost?", "answer": "Plans start at $19/month."},
            {"question": "Is there a free trial?", "answer": "Yes, 14 days, no card required."},
        ]
    },
    "person": {
        "name": "Jane Doe", "jobTitle": "Head of SEO",
        "url": "https://example.com/authors/jane",
        "sameAs": ["https://www.linkedin.com/in/janedoe"],
    },
    "breadcrumblist": {
        "items": [
            {"name": "Home", "url": "https://example.com/"},
            {"name": "Shoes", "url": "https://example.com/shoes/"},
            {"name": "Running", "url": "https://example.com/shoes/running/"},
        ]
    },
}


def build(stype, cfg):
    if stype == "organization":
        node = {"@type": "Organization"}
        for k in ("name", "url", "logo", "description", "sameAs"):
            if k in cfg:
                node[k] = cfg[k]
        return node
    if stype == "localbusiness":
        node = {"@type": "LocalBusiness"}
        for k in ("name", "url", "telephone", "priceRange"):
            if k in cfg:
                node[k] = cfg[k]
        if "address" in cfg:
            node["address"] = {"@type": "PostalAddress", **cfg["address"]}
        return node
    if stype == "person":
        node = {"@type": "Person"}
        for k in ("name", "jobTitle", "url", "sameAs", "worksFor"):
            if k in cfg:
                node[k] = cfg[k]
        return node
    if stype == "article":
        node = {"@type": "Article", "headline": cfg.get("headline"),
                "datePublished": cfg.get("datePublished")}
        if "dateModified" in cfg:
            node["dateModified"] = cfg["dateModified"]
        if "image" in cfg:
            node["image"] = cfg["image"]
        author = cfg.get("author", {})
        if isinstance(author, dict):
            node["author"] = {"@type": "Person", **author}
        else:
            node["author"] = {"@type": "Person", "name": author}
        return node
    if stype == "product":
        node = {"@type": "Product", "name": cfg.get("name")}
        for k in ("sku", "image", "description", "mpn"):
            if k in cfg:
                node[k] = cfg[k]
        if "brand" in cfg:
            node["brand"] = {"@type": "Brand", "name": cfg["brand"]}
        offers = cfg.get("offers", {})
        node["offers"] = {"@type": "Offer", "availability": f"https://schema.org/{offers.get('availability', 'InStock')}",
                          **{k: v for k, v in offers.items() if k != "availability"}}
        if "aggregateRating" in cfg:
            node["aggregateRating"] = {"@type": "AggregateRating", **cfg["aggregateRating"]}
        return node
    if stype == "faqpage":
        node = {"@type": "FAQPage", "mainEntity": []}
        for qa in cfg.get("faqs", []):
            node["mainEntity"].append({
                "@type": "Question", "name": qa.get("question"),
                "acceptedAnswer": {"@type": "Answer", "text": qa.get("answer")},
            })
        return node
    if stype == "breadcrumblist":
        node = {"@type": "BreadcrumbList", "itemListElement": []}
        for i, item in enumerate(cfg.get("items", []), start=1):
            node["itemListElement"].append({
                "@type": "ListItem", "position": i,
                "name": item.get("name"), "item": item.get("url"),
            })
        return node
    sys.exit(f"unsupported type: {stype}")


def main():
    ap = argparse.ArgumentParser(description="Generate JSON-LD structured data.")
    ap.add_argument("--type", required=True, type=str.lower, choices=sorted(REQUIRED),
                    help="schema type to generate")
    ap.add_argument("--input", help="path to JSON config file")
    ap.add_argument("--sample", action="store_true", help="print a sample config and exit")
    args = ap.parse_args()

    if args.sample:
        print(json.dumps(SAMPLES[args.type], indent=2))
        return

    if not args.input:
        sys.exit("provide --input <file.json>, or use --sample to see the expected fields")

    try:
        with open(args.input, "r", encoding="utf-8") as f:
            cfg = json.load(f)
    except OSError as e:
        sys.exit(f"could not read input: {e}")
    except json.JSONDecodeError as e:
        sys.exit(f"invalid JSON in {args.input}: {e}")

    missing = [k for k in REQUIRED[args.type] if k not in cfg or cfg[k] in (None, "", [])]
    if missing:
        print(f"WARNING: missing required field(s) for {args.type}: {', '.join(missing)}",
              file=sys.stderr)
        print("The output may not be eligible for rich results until these are added.\n",
              file=sys.stderr)

    node = build(args.type, cfg)
    node = {"@context": CONTEXT, **node}
    block = json.dumps(node, indent=2, ensure_ascii=False)

    print('<script type="application/ld+json">')
    print(block)
    print("</script>")
    print("\nValidate at https://search.google.com/test/rich-results before deploying.",
          file=sys.stderr)


if __name__ == "__main__":
    main()
