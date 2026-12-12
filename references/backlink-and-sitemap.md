# Backlinks & Sitemaps Reference

Adapted from claude-seo `seo-backlinks` and `seo-sitemap` skills for Antigravity.

---

## Backlink Analysis (`seo-backlinks`)

1. **Profile Metrics** (via DataForSEO / Moz / Ahrefs / GSC Links):
   - Referring domains vs total backlinks
   - Domain/Page authority distribution
   - Dofollow vs Nofollow ratio
2. **Anchor Text Distribution**:
   - Branded, URL, generic vs exact-match commercial (flag over-optimization >15–20% exact match)
3. **Toxic / Spam Signals**:
   - Link farms, PBN footprints, sudden unnatural spikes, irrelevant foreign-language spam
4. **Competitor Link Gap**:
   - Domains linking to 2+ competitors but not target site
   - Linkable assets (original research, free tools, calculators, statistics pages)
5. **Broken Backlinks**:
   - High-authority external links pointing to 404 pages → 301 redirect to relevant live page

---

## Sitemap Analysis & Generation (`seo-sitemap`)

1. **Discovery**: Check `/robots.txt` `Sitemap:` directives + common paths (`/sitemap.xml`, `/sitemap_index.xml`, `/wp-sitemap.xml`)
2. **Validation**:
   - Valid XML (UTF-8, proper `<urlset>` / `<sitemapindex>`)
   - ≤50,000 URLs and ≤50MB uncompressed per file
   - Only 200 OK canonical indexable URLs (no 3xx, 4xx, 5xx, noindex, or non-canonical URLs)
   - Accurate `<lastmod>` (ISO 8601; don't fake today's date on unchanged pages)
   - Ignore `<priority>` and `<changefreq>` (Google ignores them)
3. **Run**: `python scripts/seo-sitemap.py <url> --json` to discover and validate sitemaps automatically