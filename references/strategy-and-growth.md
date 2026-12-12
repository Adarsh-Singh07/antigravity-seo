# International (Hreflang), Clustering, Content Briefs & Programmatic SEO

Adapted from claude-seo `seo-hreflang`, `seo-cluster`, `seo-content-brief`, `seo-programmatic`, `seo-competitor-pages`, `seo-sxo`, `seo-plan`, `seo-flow`, `seo-page`, and `seo-drift` skills.

---

## Hreflang (`seo-hreflang`)
- Valid ISO 639-1 language (`en`, `es`) + optional ISO 3166-1 region (`en-US`, `en-GB`)
- **Bidirectional / Return links**: Every page must reference itself and all alternates
- **`x-default`**: Fallback for unmatched languages/regions
- **Canonical alignment**: Hreflang URLs must be self-canonical (never point hreflang to a non-canonical/redirecting URL)
- Delivery: HTML `<link rel="alternate" hreflang="...">`, HTTP `Link` header (for PDFs), or XML Sitemap

## Semantic Clustering & Content Briefs (`seo-cluster`, `seo-content-brief`)
- Group keywords by **SERP overlap & search intent** (Informational, Commercial, Transactional, Navigational)
- **Hub-and-Spoke**: 1 Pillar page ↔ N Cluster articles with bidirectional contextual internal links
- **Content Brief**: Target primary/secondary keywords, search intent, word count target, H1/H2/H3 outline, questions to answer (PAA), E-E-A-T requirements, internal link targets, Schema type

## Programmatic SEO & Competitor Pages (`seo-programmatic`, `seo-competitor-pages`)
- **Anti-Doorway Rule**: Every programmatic page must provide unique value/data (avoid thin city-swap or keyword-swap spam)
- **Competitor Comparison Pages** (`[Brand] vs [Competitor]`, `Best [Competitor] Alternatives`):
  - Honest feature matrix, pricing comparison, use-case fit, migration path, verifiable claims, `FAQPage` / `Product` schema

## SXO, Strategic Planning & FLOW (`seo-sxo`, `seo-plan`, `seo-flow`)
- **SXO**: Combine SEO + UX/CRO — above-the-fold clarity, fast time-to-value, clear CTAs, SERP snippet CTR optimization
- **Strategic Planning**: Tailor roadmap to business model (SaaS, E-commerce, Local, Publisher, Agency) in 30/60/90-day phases
- **FLOW**: Evidence-led SEO execution — hypothesis → baseline measurement → change → post-change validation

## Single-Page Deep Dive (`seo-page`) & Drift Monitoring (`seo-drift`)
- **Single Page**: Full technical + content + schema + CWV + GEO check on one URL
- **Drift Monitoring**: Compare current snapshot (`status`, `title`, `canonical`, `meta robots`, `h1`, `word_count`, `schema`, `robots.txt`) against saved baseline JSON to catch silent regressions early