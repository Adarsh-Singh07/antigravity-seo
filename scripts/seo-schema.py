#!/usr/bin/env python3
"""Extract and validate JSON-LD Schema.org blocks from a URL."""
from __future__ import annotations

import argparse
import json
import re
from typing import Any

from seo_fetch_helper import fetch_page_simple

JSONLD_RE = re.compile(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', re.I | re.S)


def extract_and_validate(url: str) -> dict[str, Any]:
    res = fetch_page_simple(url)
    if not res.get("success"):
        return {"success": False, "error": res.get("error"), "url": url}

    blocks = JSONLD_RE.findall(res["html"])
    parsed_blocks: list[dict[str, Any]] = []
    errors: list[str] = []

    for idx, raw in enumerate(blocks):
        try:
            data = json.loads(raw.strip())
            items = data if isinstance(data, list) else data.get("@graph", [data]) if isinstance(data, dict) else [data]
            types = [item.get("@type") for item in items if isinstance(item, dict) and "@type" in item]
            parsed_blocks.append({"index": idx, "valid_json": True, "types": types, "data": data})
        except json.JSONDecodeError as e:
            errors.append(f"Block {idx}: Invalid JSON ({e})")
            parsed_blocks.append({"index": idx, "valid_json": False, "error": str(e)})

    return {
        "success": True,
        "url": url,
        "blocks_found": len(blocks),
        "errors": errors,
        "blocks": parsed_blocks,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract and validate JSON-LD Schema.org")
    parser.add_argument("url")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    print(json.dumps(extract_and_validate(args.url), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
