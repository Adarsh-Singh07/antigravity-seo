# Content Quality & E-E-A-T Reference

Adapted from claude-seo `seo-content` skill for Antigravity.

---

## E-E-A-T Framework (Google Search Quality Rater Guidelines)

| Pillar | Signals to Check |
|--------|------------------|
| **Experience** | First-hand evidence, case studies, original photos/screenshots, real usage details |
| **Expertise** | Author bio with credentials, technical depth, accurate terminology, citations |
| **Authoritativeness** | Brand mentions, backlinks from respected sources, industry recognition |
| **Trustworthiness** | HTTPS, clear contact info, editorial policy, privacy/terms, accurate claims, no deceptive UX |

---

## Minimum Word Count Guidelines (by Page Type)

| Page Type | Minimum Words | Notes |
|-----------|---------------|-------|
| Blog / Article | 800+ | Long-form pillar: 2,000+ |
| Product Page | 300+ | Unique description + specs + reviews |
| Category Page | 200+ | Intro + buying guide + FAQs |
| Local Landing Page | 500+ | Service details + local proof + NAP |
| Homepage | 300+ | Clear value prop + navigation + trust |

*Note: Word count is a heuristic, not a ranking factor. Depth and completeness matter more than length.*

---

## On-Page Content Checks

1. **Title Tag**: 50–60 chars, primary keyword near start, unique across site, compelling CTR
2. **Meta Description**: 150–160 chars, includes keyword, clear CTA, unique
3. **H1 Tag**: One per page, matches search intent, distinct from title if helpful
4. **Heading Hierarchy**: Logical H1 → H2 → H3 (no skipped levels)
5. **Internal Linking**: Contextual links to pillar/related pages, descriptive anchor text
6. **External Links**: Cite authoritative primary sources
7. **Readability**: Short paragraphs (2–4 lines), bullet lists, tables, clear subheadings
8. **Freshness**: Publication/update dates visible, content current (no stale years/stats)
9. **Duplicate / Cannibalization**: No multiple pages targeting identical intent

---

## AI-Generated Content Policy (Google)
- Google rewards **helpful, reliable, people-first content**, regardless of how it was produced
- Scaled content abuse (mass-producing low-value pages to manipulate rankings) violates spam policies
- Check for: generic filler, lack of original insight, missing first-hand experience, repetitive phrasing

---

## Verification
- Extract text via `scripts/seo-fetch.py` or Chrome DevTools MCP `evaluate_script`
- Measure word count, heading structure, link counts, readability
- Check author markup (`Person` schema, visible author bio)
- Report findings with exact quotes/counts from the page