# External Integrations Reference (Google, Bing, DataForSEO, PostHog)

Adapted from claude-seo `seo-google`, `seo-bing`, `seo-dataforseo`, and `seo-posthog` skills.

---

## 1. Google APIs (`seo-google`)
- **Google Search Console (GSC)**: URL Inspection (indexation status, canonical selected by Google, mobile usability), Search Analytics (clicks, impressions, CTR, avg position)
- **PageSpeed Insights (PSI) & CrUX**:
  - Lab + 28-day field CWV (LCP, INP, CLS)
  - CrUX History: 25-week trend using `formFactor: "PHONE"` (all-devices hides mobile failures)
- *Never guess GSC/CrUX metrics when credentials are absent — mark as "not measured" and use Lighthouse lab data via Chrome DevTools MCP as proxy.*

## 2. Bing Webmaster & IndexNow (`seo-bing`)
- Bing Webmaster data: crawl stats, indexation, keyword reports
- **IndexNow**: Instant URL submission (`POST https://api.indexnow.org/indexnow`) for Bing, Yandex, Naver, Seznam

## 3. DataForSEO MCP (`seo-dataforseo`)
When DataForSEO MCP tools are connected:
- `on_page_instant_pages` → live status, timing, broken links, on-page checks
- `on_page_lighthouse` → Lighthouse performance, accessibility, SEO
- `domain_analytics_technologies_domain_technologies` → tech stack detection
- Backlinks, keyword volume, SERP, and local geo-grid APIs

## 4. PostHog MCP (`seo-posthog`)
When PostHog MCP server is connected (GA4 alternative):
- Verify `$pageview` events exist
- Query organic search visits, top organic landing pages, device/country/referrer breakdowns via HogQL (`execute-sql`)
- Pair with `seo-google` for keyword/query data (PostHog has no keyword data)