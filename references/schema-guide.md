# Schema.org & Structured Data Reference

Adapted from claude-seo `seo-schema` skill for Antigravity.

---

## Core Rules
- **JSON-LD** is Google's preferred format (over Microdata/RDFa)
- **Must match visible page content** (no hidden/spammy markup)
- **Include in initial server-rendered HTML** for time-sensitive types (Product, Offer, Event)
- Validate syntax (valid JSON) + Google Rich Results eligibility

---

## High-Value Schema Types by Site Type

| Site Type | Priority Schemas |
|-----------|-----------------|
| **All Sites** | `Organization` / `Person`, `WebSite` (with `SearchAction`), `BreadcrumbList` |
| **Blog / Publisher** | `Article` / `NewsArticle` / `BlogPosting`, `Person` (author), `FAQPage` |
| **E-commerce** | `Product`, `Offer`, `AggregateRating`, `Review`, `MerchantReturnPolicy` |
| **SaaS / B2B** | `SoftwareApplication`, `FAQPage`, `HowTo`, `Organization` |
| **Local Business** | `LocalBusiness` (or subtype: `Restaurant`, `Dentist`, etc.), `PostalAddress`, `OpeningHoursSpecification`, `GeoCoordinates` |
| **Courses / EdTech** | `Course`, `CourseInstance`, `Organization` |
| **Events** | `Event`, `Place`, `Offer` |
| **Jobs** | `JobPosting` |
| **Recipes** | `Recipe` |
| **Video** | `VideoObject` |

---

## Common Validation Errors

1. Missing `@context: "https://schema.org"` or invalid `@type`
2. Missing required properties (e.g., `Product` without `name`, `offers`, or `review`/`aggregateRating`)
3. Invalid date formats (must be ISO 8601: `YYYY-MM-DD` or `YYYY-MM-DDTHH:MM:SSZ`)
4. Relative URLs in `url`, `image`, `@id` (must be absolute `https://...`)
5. Mismatched currency/price formats (`priceCurrency: "USD"`, `price: "29.99"` without `$`)
6. `FAQPage` used for non-FAQ or promotional content (Google restricts FAQ rich results to authoritative/govt/health sites, though still useful for AI/GEO)
7. Deprecated types (`HowTo` rich results deprecated on desktop/mobile, though still valid Schema.org for AI extraction)

---

## Detection & Validation Workflow

1. Extract all `<script type="application/ld+json">` blocks via `scripts/seo-schema.py` or Chrome DevTools MCP `evaluate_script`
2. Parse JSON and check for syntax errors
3. Verify `@context`, `@type`, and required properties
4. Cross-check against visible page content (title, price, author, dates)
5. Generate ready-to-paste JSON-LD fixes for missing/broken schemas