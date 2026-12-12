# Antigravity SEO

An **Antigravity agent skill** for comprehensive, evidence-backed SEO analysis.
It ports the full capability of the [claude-seo](https://github.com/AgriciDaniel/claude-seo)
Claude Code plugin — **29 sub-skills and 20 specialist agents** — into a single
Antigravity-native skill that uses Antigravity's built-in browser, subagent
delegation, and MCP servers instead of a custom runtime.

It audits technical SEO, content quality (E-E-A-T), structured data, Core Web
Vitals, AI search readiness (GEO/AEO), local / e-commerce / international SEO,
backlinks, sitemaps, and more — and reports only what it actually measured, with
the evidence attached.

> **Adapted from** [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo)
> (MIT). The original is a Claude Code plugin; this repo is the Antigravity
> equivalent. Credits to Agrici Daniel and contributors.

---

## What's inside

| Path | Purpose |
|------|---------|
| `SKILL.md` | The skill itself — progressive disclosure, workflows, subagent roles, verification rules |
| `references/` | 10 on-demand domain references (loaded only when needed, to save context) |
| `resources/` | Report & action-plan templates |
| `scripts/` | SSRF-safe Python helper scripts (stdlib only — no dependencies) |

The skill covers **all 29 original domains**:

`orchestrator` · `technical` · `content` · `schema` · `geo` · `agentic` ·
`local` · `ecommerce` · `backlinks` · `sitemap` · `images` · `hreflang` ·
`cluster` · `flow` · `drift` · `google` · `bing` · `dataforseo` · `page` ·
`plan` · `programmatic` · `shopify` · `sxo` · `competitor-pages` ·
`content-brief` · `image-gen` · `maps` · `posthog`

…and **20 specialist subagent roles** that are dispatched via Antigravity's
`invoke_subagent` tool rather than Claude Code agent files.

---

## Requirements

- **Antigravity** (IDE or CLI) with the skill-discovery system.
- **Python 3.11+** (standard library only — no `pip install` needed).
- Optional, to unlock deeper data:
  - **Chrome DevTools MCP** — for JS rendering, Lighthouse / Core Web Vitals, and
    Agentic Browsing checks (built into Antigravity's browser tooling).
  - MCP servers for **DataForSEO**, **Google APIs** (GSC / CrUX / PageSpeed),
    **Bing Webmaster**, and **PostHog**. Without these, the skill still works and
    simply marks those categories as `not measured`.

---

## Installation

The skill is a self-contained folder. Point Antigravity at it in one of the
discovery locations:

### Option A — Global (available in every project)

```powershell
# Windows
git clone https://github.com/<you>/antigravity-seo "$env:USERPROFILE\.gemini\config\skills\antigravity-seo"

# macOS / Linux
git clone https://github.com/<you>/antigravity-seo "$HOME/.gemini/config/skills/antigravity-seo"
```

### Option B — Workspace (shared with your team via VCS)

```bash
mkdir -p .agents/skills
git clone https://github.com/<you>/antigravity-seo .agents/skills/antigravity-seo
```

### Option C — Copy into an existing plugin / skill root

Drop the folder anywhere a skill lives (`skills/antigravity-seo/`) as long as
`SKILL.md` is at the top of that folder.

Then **start a new Antigravity conversation** so the skill is discovered, and
confirm it's available (e.g. ask "which SEO skills are available?").

---

## How to use it

Just ask in plain language. The skill's `description` + `triggers` let
Antigravity activate it automatically for SEO requests.

### Run an audit

```text
Use antigravity-seo to run a full audit on https://example.com
```

### Target a specific domain

```text
Check technical SEO for https://example.com
Analyze content quality (E-E-A-T) for https://example.com
Validate Schema.org / JSON-LD markup for https://example.com
Check GEO / AEO (AI-search) readiness for https://example.com
Audit local SEO for https://example.com
Analyze e-commerce SEO for https://store.example.com
Review backlinks for https://example.com
Analyze the sitemap for https://example.com
Check image SEO for https://example.com
Verify hreflang for https://example.com
Monitor SEO drift for https://example.com
Run a deep single-page analysis of https://example.com/pricing
Create an SEO content brief for "best project management software"
Generate a competitor comparison page for "ToolA vs ToolB"
Create an SEO plan for a B2B SaaS company
```

### What you get back

Every non-trivial response follows a fixed evidence-first format:

```
## What Changed     → what was analyzed / found
## Evidence         → the actual observed output (HTTP status, headers,
                       Lighthouse scores, JSON-LD blocks, screenshots)
## Why              → rationale for priority ranking and the recommendation
```

Findings are severity-ranked (Critical → Low) and every category is scored 0–100
**only for what was actually measured** — unmeasured categories are reported as
`not measured`, never guessed.

---

## The helper scripts (optional, stdlib-only)

The skill can call these directly. They are safe: they refuse private / loopback
/ cloud-metadata addresses (SSRF + DNS-rebinding protection) and treat fetched
content as untrusted data.

```powershell
cd .agents/skills/antigravity-seo   # or your installed path

python scripts/seo-fetch.py   https://example.com --json        # page + security headers
python scripts/seo-sitemap.py https://example.com --json        # sitemap discovery + XML validation
python scripts/seo-schema.py  https://example.com --json        # extract + validate JSON-LD
python scripts/seo-geo-check.py https://example.com --json     # llms.txt / ai-catalog / WebMCP / AI bots
python scripts/seo-crawl.py   https://example.com --max-pages 50 --max-depth 4 --json
```

To audit a **local / private host** (e.g. a staging site) you control, allowlist
it — never for a host you don't control:

```powershell
$env:CLAUDE_SEO_LOCAL_TARGETS = "localhost:3000,127.0.0.1:8080"
python scripts/seo-fetch.py http://localhost:3000 --json
```

Behind a sandboxed proxy that only reaches the internet through `127.0.0.1`,
allowlist the proxy the same way:

```powershell
$env:CLAUDE_SEO_TRUSTED_PROXIES = "127.0.0.1:3128"
```

---

## How it maps to Antigravity

| Original (claude-seo, Claude Code) | This repo (Antigravity) |
|------------------------------------|-------------------------|
| 29 sub-skills (`seo-*`) | One skill + 10 on-demand `references/` (progressive disclosure) |
| 20 specialist agents (`agents/*.md`) | 20 subagent roles dispatched via `invoke_subagent` |
| Custom Playwright / Node runtime | Built-in **Chrome DevTools MCP** (render, Lighthouse, network, screenshots) |
| `bin/` launcher + plugin hooks | Stdlib Python scripts in `scripts/` (no install) |
| AI image-gen sub-skill | Antigravity `image-generator` subagent |
| MCP extensions (optional) | Optional MCP servers (DataForSEO, Google, Bing, PostHog) |

---

## License & attribution

- This project is **MIT licensed**.
- Adapted from [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo)
  by Agrici Daniel and contributors (MIT). SEO methodology, checklists, and
  crawler taxonomy are drawn from that project and from public Google / Search
  documentation.
