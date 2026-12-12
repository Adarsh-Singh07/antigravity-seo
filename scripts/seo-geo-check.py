#!/usr/bin/env python3
"""GEO / Agentic Readiness checker (llms.txt, ai-catalog.json, WebMCP, AI crawler policy)."""
from __future__ import annotations

import argparse
import json
from urllib.parse import urlparse

from seo_fetch_helper import fetch_page_simple

AI_BOTS = [
    "GPTBot",
    "OAI-SearchBot",
    "ChatGPT-User",
    "ClaudeBot",
    "Claude-SearchBot",
    "PerplexityBot",
    "Google-Extended",
    "Bytespider",
    "Applebot-Extended",
    "CCBot",
]


def check_geo(url: str) -> dict:
    p = urlparse(url)
    origin = f"{p.scheme}://{p.netloc}"

    endpoints = {
        "robots_txt": f"{origin}/robots.txt",
        "llms_txt": f"{origin}/llms.txt",
        "llms_full_txt": f"{origin}/llms-full.txt",
        "ai_catalog_root": f"{origin}/ai-catalog.json",
        "ai_catalog_well_known": f"{origin}/.well-known/ai-catalog.json",
        "mcp_manifest": f"{origin}/.well-known/mcp-manifest.json",
    }

    checks = {}
    for key, ep in endpoints.items():
        res = fetch_page_simple(ep, timeout=15)
        checks[key] = {
            "url": ep,
            "present": bool(res.get("success") and res.get("status_code") == 200),
            "status_code": res.get("status_code"),
            "size": res.get("content_length", 0),
        }

    robots_mentions = {}
    robots_res = fetch_page_simple(endpoints["robots_txt"], timeout=15)
    if robots_res.get("success"):
        txt = robots_res["html"]
        for bot in AI_BOTS:
            robots_mentions[bot] = bot.lower() in txt.lower()

    return {
        "origin": origin,
        "discovery_files": checks,
        "ai_bots_mentioned_in_robots": robots_mentions,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Check GEO/AEO and Agentic readiness")
    parser.add_argument("url")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    print(json.dumps(check_geo(args.url), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
