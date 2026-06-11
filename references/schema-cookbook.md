# Schema Markup Cookbook

Ready-to-adapt JSON-LD recipes for the most important Schema.org types in SEO. All examples use `application/ld+json` in a `<script>` tag — Google's recommended format.

**Rules before using any recipe:**
1. Only mark up content that is actually visible on the page.
2. Fill real values — never leave placeholder text.
3. Validate every block at: schema.org/SchemaVersion and Google's Rich Results Test.
4. Run before shipping; invalid JSON-LD fails silently.

---

## Organization

Use on: Homepage, About page. Anchors the brand entity in Google's Knowledge Graph.

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Acme Corp",
  "url": "https://www.acme.com",
  "logo": "https://www.acme.com/images/logo.png",
  "description": "One-to-two sentence description matching the on-page About text.",
  "foundingDate": "2015",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "123 Main St",
    "addressLocality": "Austin",
    "addressRegion": "TX",
    "postalCode": "78701",
    "addressCountry": "US"
  },
  "contactPoint": {
    "@type": "ContactPoint",
    "telephone": "+1-800-555-0100",
    "contactType": "customer service"
  },
  "sameAs": [
    "https://www.linkedin.com/company/acme-corp",
    "https://twitter.com/acme",
    "https://en.wikipedia.org/wiki/Acme_Corp"
  ]
}
```

**Notes:** `sameAs` is the entity anchor — link to every authoritative profile (LinkedIn, Crunchbase, Wikipedia/Wikidata, Google Business, industry directories). Add only profiles you control or are definitively about you.

---

## LocalBusiness

Use on: Homepage or location page for businesses with a physical presence or service area.

```json
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "Acme Plumbing",
  "image": "https://www.acmeplumbing.com/images/storefront.jpg",
  "url": "https://www.acmeplumbing.com",
  "telephone": "+1-512-555-0199",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "456 Oak Ave",
    "addressLocality": "Austin",
    "addressRegion": "TX",
    "postalCode": "78702",
    "addressCountry": "US"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": 30.2672,
    "longitude": -97.7431
  },
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"],
      "opens": "08:00",
      "closes": "18:00"
    }
  ],
  "priceRange": "$$",
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "4.8",
    "reviewCount": "127"
  },
  "sameAs": [
    "https://www.google.com/maps?cid=XXXXXXXXXXXXXXX",
    "https://www.yelp.com/biz/acme-plumbing-austin"
  ]
}
```

**Use more specific `@type` where appropriate:** `Plumber`, `Restaurant`, `MedicalClinic`, `LawFirm`, `AutoRepair`, etc. See schema.org/LocalBusiness for the full hierarchy.

---

## Article / BlogPosting

Use on: Blog posts, news articles, editorial content. Enables date display and author rich results.

```json
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "How to Optimize Core Web Vitals",
  "description": "A step-by-step guide to achieving good LCP, INP, and CLS scores.",
  "image": "https://www.example.com/images/cwv-guide.jpg",
  "datePublished": "2026-03-01",
  "dateModified": "2026-06-01",
  "author": {
    "@type": "Person",
    "name": "Jane Smith",
    "url": "https://www.example.com/authors/jane-smith",
    "sameAs": "https://www.linkedin.com/in/janesmith"
  },
  "publisher": {
    "@type": "Organization",
    "name": "Example Blog",
    "logo": {
      "@type": "ImageObject",
      "url": "https://www.example.com/images/logo.png"
    }
  },
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://www.example.com/blog/core-web-vitals-guide"
  }
}
```

**Notes:** `dateModified` must reflect a real content update — not a fake freshness signal. Connect `author` to the Person schema below for entity linkage.

---

## Person

Use on: Author bio pages or embedded in Article schema for credentialed authors.

```json
{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "Jane Smith",
  "url": "https://www.example.com/authors/jane-smith",
  "image": "https://www.example.com/images/jane-smith.jpg",
  "jobTitle": "SEO Director",
  "worksFor": {
    "@type": "Organization",
    "name": "Example Agency",
    "url": "https://www.example.com"
  },
  "description": "Jane has 12 years of experience in technical SEO and has been published in industry publications.",
  "sameAs": [
    "https://www.linkedin.com/in/janesmith",
    "https://twitter.com/janesmith",
    "https://example.com/author/jane-smith"
  ]
}
```

---

## FAQPage

Use on: Pages with genuine question-and-answer content (not fabricated Q&A for schema purposes). Enables accordion-style rich results.

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What is the ideal LCP score for SEO?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Google considers LCP scores below 2.5 seconds as 'Good'. Between 2.5 and 4 seconds is 'Needs Improvement'. Above 4 seconds is 'Poor' and may suppress rankings."
      }
    },
    {
      "@type": "Question",
      "name": "How often should I update my XML sitemap?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Your sitemap should update automatically whenever new pages are published or URLs change. Most CMS platforms and sitemap plugins handle this automatically. Manually verify in Google Search Console that the submitted sitemap stays current."
      }
    }
  ]
}
```

**Notes:** Google has restricted FAQPage rich results to authoritative government and health sites for most queries as of 2023. The schema still signals content structure to crawlers and feeds AI Overviews even when rich result display is limited.

---

## Product

Use on: Ecommerce product pages. Enables price, availability, and rating in search results.

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Acme Pro Running Shoes",
  "image": [
    "https://www.example.com/shoes/acme-pro-blue-1.jpg",
    "https://www.example.com/shoes/acme-pro-blue-2.jpg"
  ],
  "description": "Lightweight, responsive running shoes for road and trail.",
  "sku": "ACME-PRO-BLU-10",
  "brand": {
    "@type": "Brand",
    "name": "Acme"
  },
  "offers": {
    "@type": "Offer",
    "url": "https://www.example.com/shoes/acme-pro",
    "priceCurrency": "USD",
    "price": "129.99",
    "priceValidUntil": "2027-01-01",
    "availability": "https://schema.org/InStock",
    "itemCondition": "https://schema.org/NewCondition",
    "shippingDetails": {
      "@type": "OfferShippingDetails",
      "shippingRate": {
        "@type": "MonetaryAmount",
        "value": "0",
        "currency": "USD"
      },
      "deliveryTime": {
        "@type": "ShippingDeliveryTime",
        "businessDays": {
          "@type": "OpeningHoursSpecification",
          "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"]
        },
        "cutoffTime": "17:00:00-05:00",
        "handlingTime": {
          "@type": "QuantitativeValue",
          "minValue": 0,
          "maxValue": 1,
          "unitCode": "DAY"
        },
        "transitTime": {
          "@type": "QuantitativeValue",
          "minValue": 2,
          "maxValue": 5,
          "unitCode": "DAY"
        }
      }
    }
  },
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "4.7",
    "reviewCount": "348"
  }
}
```

---

## BreadcrumbList

Use on: All inner pages to reflect navigation hierarchy in SERPs.

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Home",
      "item": "https://www.example.com/"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "Blog",
      "item": "https://www.example.com/blog/"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "Core Web Vitals Guide",
      "item": "https://www.example.com/blog/core-web-vitals-guide"
    }
  ]
}
```

---

## HowTo

Use on: Step-by-step instructional content. May display step list in rich results.

```json
{
  "@context": "https://schema.org",
  "@type": "HowTo",
  "name": "How to Submit Your Sitemap to Google Search Console",
  "totalTime": "PT10M",
  "step": [
    {
      "@type": "HowToStep",
      "name": "Open Google Search Console",
      "text": "Go to search.google.com/search-console and select your property."
    },
    {
      "@type": "HowToStep",
      "name": "Navigate to Sitemaps",
      "text": "In the left sidebar, click 'Sitemaps' under the Indexing section."
    },
    {
      "@type": "HowToStep",
      "name": "Enter your sitemap URL",
      "text": "Type the path to your sitemap (e.g., sitemap.xml) and click Submit."
    }
  ]
}
```

---

## VideoObject

Use on: Pages featuring a hosted or embedded video as primary content.

```json
{
  "@context": "https://schema.org",
  "@type": "VideoObject",
  "name": "Core Web Vitals Explained in 5 Minutes",
  "description": "A quick overview of LCP, INP, and CLS — what they measure and how to fix them.",
  "thumbnailUrl": "https://www.example.com/videos/cwv-thumb.jpg",
  "uploadDate": "2026-04-01",
  "duration": "PT5M32S",
  "contentUrl": "https://www.example.com/videos/cwv-explained.mp4",
  "embedUrl": "https://www.youtube.com/embed/XXXXXXXXXXX"
}
```

---

## Event

Use on: Event listing pages.

```json
{
  "@context": "https://schema.org",
  "@type": "Event",
  "name": "SEO Summit 2026",
  "startDate": "2026-09-15T09:00:00-05:00",
  "endDate": "2026-09-16T17:00:00-05:00",
  "eventStatus": "https://schema.org/EventScheduled",
  "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
  "location": {
    "@type": "Place",
    "name": "Austin Convention Center",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "500 E Cesar Chavez St",
      "addressLocality": "Austin",
      "addressRegion": "TX",
      "postalCode": "78701",
      "addressCountry": "US"
    }
  },
  "organizer": {
    "@type": "Organization",
    "name": "Example Events",
    "url": "https://www.example.com"
  },
  "offers": {
    "@type": "Offer",
    "url": "https://www.example.com/events/seo-summit-2026/tickets",
    "price": "499",
    "priceCurrency": "USD",
    "availability": "https://schema.org/InStock"
  }
}
```

---

## Validation Checklist

Before deploying any schema:

- [ ] All content in schema is visible on the page
- [ ] No placeholder text remains
- [ ] Valid JSON (no trailing commas, proper quotes)
- [ ] Tested in Google Rich Results Test (search.google.com/test/rich-results)
- [ ] Tested in Schema.org validator (validator.schema.org)
- [ ] dateModified reflects a real update, not a fake freshness signal
- [ ] Entity connections made (Article links to Person; Person links to Organization)
- [ ] sameAs URLs are live and point to the correct entity
