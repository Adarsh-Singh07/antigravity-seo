# Full Site SEO Audit Orchestrator Reference

Adapted from claude-seo `seo-audit` skill for Antigravity.

---

## Process

### Stage 0: Fetch-Once Corpus Sharing (`{domain}-audit/raw/`)
1. **Render homepage once** using Antigravity's Chrome DevTools MCP (`navigate_page`, `evaluate_script`, `lighthouse_audit`):
   - Save rendered HTML to `{domain}-audit/raw/homepage.html`
   - Save JSON response (status, headers, metrics) to `{domain}-audit/raw/homepage.json`
2. **Fetch `robots.txt`** and run `scripts/seo-sitemap.py <url> --json`, saving under `{domain}-audit/raw/`.
3. **Crawl internal links** using `scripts/seo-crawl.py <url> --max-pages 100 --max-depth 4 --output {domain}-audit/raw/crawl-summary.json --json`.
   - Respects `robots.txt` by default
   - Pass `--max-pages 500` for full 500-page ceiling
   - For Shopify with Crawler Access signature: check `seo-shopify` skill first

### Stage 1: Industry & Tech Stack Detection
Detect from homepage HTML, headers, and crawl:
- **Industry**: SaaS, E-commerce, Local Business, Publisher/Media, Agency, Portfolio, Marketplace
- **CMS/Framework**: WordPress, Shopify, Next.js, Astro, Remix, SvelteKit, Webflow, Wix, Squarespace, Custom
- **Multi-language**: Check `hreflang`, `/en/`, `/fr/`, `lang` attributes
- **Local signals**: Address, phone, Google Maps embed, LocalBusiness schema

### Stage 2: Parallel Subagent Delegation
Fan out relevant specialists via `invoke_subagent`:

**Always run:**
- `seo-technical` — Crawlability, indexability, security, CWV, JS rendering
- `seo-content` — E-E-A-T, thin content, topic coverage
- `seo-schema` — Structured data detection & validation
- `seo-geo` — AI Overviews / ChatGPT / Perplexity readiness
- `seo-agentic` — Lighthouse Agentic Browsing, llms.txt, WebMCP
- `seo-images` — Image optimization & structured data
- `seo-sitemap` — Sitemap analysis

**Conditional (based on detection/available tools):**
- `seo-local` — If local signals detected
- `seo-ecommerce` — If e-commerce/product signals detected
- `seo-shopify` — If Shopify detected
- `seo-hreflang` — If multi-language detected
- `seo-backlinks` — If DataForSEO/Moz MCP available
- `seo-google` — If Google API credentials configured (GSC, CrUX, PSI)
- `seo-bing` — If Bing Webmaster configured
- `seo-dataforseo` — If DataForSEO MCP available
- `seo-posthog` — If PostHog MCP available

### Stage 3: Score Aggregation
Calculate 0–100 score per category:
- Score **only what was measured**
- Unmeasured categories = `"not measured"` (never 0 or guessed)
- Weight by severity: Critical (-15), High (-8), Medium (-4), Low (-1)

### Stage 4: Deliverables
Generate:
1. `{domain}-audit/audit-data.json` — Structured JSON of all findings
2. `{domain}-audit/FULL-AUDIT-REPORT.md` — Comprehensive scored report
3. `{domain}-audit/ACTION-PLAN.md` — Impact-ranked fix plan with Ready-to-Paste Fix Kit

---

## Subagent Delegation Pattern

```python
# Fan out in parallel using invoke_subagent
invoke_subagent(
    TypeName="self",
    Role="seo-technical",
    Prompt=f"""
Audit technical SEO for {url}.
Use corpus in {domain}-audit/raw/ (homepage.html, robots.txt, crawl-summary.json).
Also use Chrome DevTools MCP (lighthouse_audit, navigate_page) for rendering and CWV.
Load references/technical-seo.md.
Return structured JSON findings with severity, evidence, and fix recommendations.
"""
)
```

---

## Verification Gate
Before finalizing:
- Every Critical/High issue has observed evidence (URL, status, header, selector, screenshot)
- Every category score matches the checks behind it
- No fabricated metrics or unverified claims
- Output ends with `VERDICT: PASS` or `VERDICT: FAIL`