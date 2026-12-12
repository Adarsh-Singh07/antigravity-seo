# Agentic Readiness Reference

Adapted from claude-seo `seo-agentic` skill for Antigravity.

---

## What It Covers
1. **Lighthouse Agentic Browsing** (fraction X of N, not 0–100 score)
2. **Accessibility Tree for Agents** (`agent-accessibility-tree` audit — P0 if failing)
3. **AI Agent Access Policy** (`robots.txt` for search vs training vs user-triggered fetchers)
4. **`llms.txt`** (Markdown site summary at `/llms.txt` and `/llms-full.txt`)
5. **Markdown Delivery** (`/page.md`, `Accept: text/markdown`, or `?format=markdown`)
6. **`ai-catalog.json`** (root or `/.well-known/ai-catalog.json`)
7. **`/.well-known/` Discovery Files** (`mcp-manifest.json`, `ai-plugin.json`, `security.txt`)
8. **WebMCP** (Model Context Protocol endpoints for browser/HTTP agents)

---

## Using Antigravity's Built-in Browser for Agentic Checks

With Chrome DevTools MCP:
1. `navigate_page` to target URL
2. `lighthouse_audit` to check SEO, Accessibility, and Agentic Browsing audits
3. `take_snapshot` to inspect the **accessibility tree** directly (verifies semantic landmarks, labels, roles, and readable structure for agents)
4. `discover_webmcp_tools` (via `rea` MCP if applicable) or inspect `/.well-known/mcp-manifest.json`

---

## Scoring & Severity

| Check | Severity if Failing |
|-------|---------------------|
| Lighthouse `agent-accessibility-tree` failing | **P0 (Critical)** |
| 5xx on `/robots.txt` (compliant crawlers treat as Disallow: /) | **P0 (Critical)** |
| Primary content missing from raw HTML (JS-only) | **P1 (High)** |
| AI search crawlers blocked unintentionally | **P1 (High)** |
| Missing `/llms.txt` | **P2 (Medium)** |
| No Markdown delivery / `ai-catalog.json` | **P3 (Low / Opportunity)** |
| No WebMCP endpoint | **P3 (Low / Opportunity)** |

*Keep local Agent-UX 0–100 heuristic distinct from Lighthouse's X/N fraction.*