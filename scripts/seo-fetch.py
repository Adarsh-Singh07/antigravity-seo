#!/usr/bin/env python3
"""SSRF-safe page fetcher for SEO analysis (headers, status, HTML, security headers)."""
from __future__ import annotations

import argparse
import ipaddress
import json
import os
import socket
import ssl
import sys
import urllib.error
import urllib.request
from typing import Any, Dict
from urllib.parse import urlparse


def _allowed_local_targets() -> set[str]:
    raw = os.environ.get("CLAUDE_SEO_LOCAL_TARGETS", "")
    return {item.strip().lower() for item in raw.split(",") if item.strip()}


def is_blocked_host(host: str, port: int | None = None) -> tuple[bool, str]:
    host_lower = host.lower().strip("[]")
    if not host_lower:
        return True, "Empty hostname"

    allowed = _allowed_local_targets()
    host_port = f"{host_lower}:{port}" if port else host_lower
    if host_lower in allowed or host_port in allowed:
        # Cloud metadata endpoints stay blocked even if allowlisted
        if host_lower in {"169.254.169.254", "metadata.google.internal"}:
            return True, f"Cloud metadata endpoint always blocked: {host_lower}"
        return False, ""

    if host_lower in {"localhost", "metadata.google.internal"}:
        return True, f"Blocked hostname: {host_lower}"

    try:
        ip = ipaddress.ip_address(host_lower)
        if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved or ip.is_multicast:
            return True, f"Blocked IP literal: {host_lower}"
    except ValueError:
        # Resolve DNS and check resolved IPs
        try:
            infos = socket.getaddrinfo(host_lower, port or 443, type=socket.SOCK_STREAM)
            for info in infos:
                resolved_ip = ipaddress.ip_address(info[4][0].split("%")[0])
                if (
                    resolved_ip.is_private
                    or resolved_ip.is_loopback
                    or resolved_ip.is_link_local
                    or resolved_ip.is_reserved
                    or resolved_ip.is_multicast
                ):
                    return True, f"Blocked resolved IP {resolved_ip} for {host_lower}"
        except socket.gaierror:
            pass

    return False, ""


def fetch_page(url: str, timeout: int = 30) -> Dict[str, Any]:
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"}:
        return {"success": False, "error": f"Unsupported scheme: {parsed.scheme}", "url": url}

    blocked, reason = is_blocked_host(parsed.hostname or "", parsed.port)
    if blocked:
        return {"success": False, "error": reason, "blocked": True, "url": url}

    ssl_context = ssl.create_default_context()
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; Antigravity-SEO/3.0; +https://github.com/AgriciDaniel/claude-seo)"
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=timeout, context=ssl_context) as resp:
            content = resp.read(5 * 1024 * 1024)  # Cap at 5MB
            headers = {k: v for k, v in resp.headers.items()}
            final_url = resp.geturl()
            sec_headers = {
                h: headers.get(h) or headers.get(h.lower())
                for h in [
                    "Strict-Transport-Security",
                    "Content-Security-Policy",
                    "X-Frame-Options",
                    "X-Content-Type-Options",
                    "Referrer-Policy",
                    "Permissions-Policy",
                    "X-Robots-Tag",
                ]
            }
            return {
                "success": True,
                "url": url,
                "final_url": final_url,
                "status_code": resp.status,
                "headers": headers,
                "security_headers": sec_headers,
                "content_length": len(content),
                "content_type": headers.get("Content-Type", ""),
                "html": content.decode("utf-8", errors="replace"),
            }
    except urllib.error.HTTPError as e:
        return {"success": False, "error": f"HTTP {e.code}: {e.reason}", "status_code": e.code, "url": url}
    except urllib.error.URLError as e:
        return {"success": False, "error": f"URL Error: {e.reason}", "url": url}
    except Exception as e:
        return {"success": False, "error": f"{type(e).__name__}: {e}", "url": url}


def main() -> int:
    parser = argparse.ArgumentParser(description="SSRF-safe SEO page fetcher")
    parser.add_argument("url", help="URL to fetch")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    parser.add_argument("--output", help="Save full HTML to file")
    parser.add_argument("--timeout", type=int, default=30)
    args = parser.parse_args()

    result = fetch_page(args.url, timeout=args.timeout)
    if args.output and result.get("success"):
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(result["html"])

    if args.json:
        out = dict(result)
        if "html" in out:
            out["html_preview"] = out["html"][:2000]
            del out["html"]
        print(json.dumps(out, indent=2))
    else:
        if result["success"]:
            print(f"OK {result['url']} -> {result['final_url']} ({result['status_code']})")
            print(f"  Size: {result['content_length']} bytes | Type: {result['content_type']}")
            for k, v in result["security_headers"].items():
                print(f"  {k}: {v or 'MISSING'}")
        else:
            print(f"FAIL {result['url']}: {result['error']}")
            return 1
    return 0 if result["success"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
