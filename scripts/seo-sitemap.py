#!/usr/bin/env python3
"""Sitemap discovery and XML validation."""
from __future__ import annotations

import argparse
import json
import re
import xml.etree.ElementTree as ET
from urllib.parse import urlparse

from seo_fetch_helper import fetch_page_simple


def discover_sitemaps(base_url: str, timeout: int = 20) -> dict:
    p = urlparse(base_url)
    origin = f"{p.scheme}://{p.netloc}"
    candidates: list[str] = []

    robots_res = fetch_page_simple(f"{origin}/robots.txt", timeout=timeout)
    robots_sitemaps: list[str] = []
    if robots_res.get("success"):
        for line in robots_res["html"].splitlines():
            if line.lower().startswith("sitemap:"):
                sm = line.split(":", 1)[1].strip()
                robots_sitemaps.append(sm)
                candidates.append(sm)

    for fallback in [f"{origin}/sitemap.xml", f"{origin}/sitemap_index.xml", f"{origin}/wp-sitemap.xml"]:
        if fallback not in candidates:
            candidates.append(fallback)

    found: list[dict] = []
    for sm_url in candidates:
        res = fetch_page_simple(sm_url, timeout=timeout)
        if not res.get("success"):
            continue
        try:
            root = ET.fromstring(res["html"])
            tag = root.tag.split("}")[-1]
            urls = [el.text for el in root.findall(".//{*}loc") if el.text]
            found.append({
                "url": sm_url,
                "type": tag,
                "url_count": len(urls),
                "sample_urls": urls[:10],
                "valid_xml": True,
            })
        except ET.ParseError as e:
            found.append({"url": sm_url, "valid_xml": False, "error": str(e)})

    return {
        "origin": origin,
        "robots_txt_sitemaps": robots_sitemaps,
        "found": found,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Discover and validate XML sitemaps")
    parser.add_argument("url", help="Site URL")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    result = discover_sitemaps(args.url)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
