#!/usr/bin/env python3
"""Bounded BFS internal link crawler respecting robots.txt."""
from __future__ import annotations

import argparse
import json
import re
from collections import deque
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse
from urllib.robotparser import RobotFileParser

from seo_fetch_helper import fetch_page_simple


class MetaLinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []
        self.title: str = ""
        self._in_title = False
        self.h1: str = ""
        self._in_h1 = False
        self.canonical: str = ""
        self.meta_robots: str = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_dict = dict(attrs)
        if tag == "a" and attr_dict.get("href"):
            self.links.append(attr_dict["href"] or "")
        elif tag == "title":
            self._in_title = True
        elif tag == "h1" and not self.h1:
            self._in_h1 = True
        elif tag == "link" and "canonical" in (attr_dict.get("rel") or "").lower():
            self.canonical = attr_dict.get("href") or ""
        elif tag == "meta" and (attr_dict.get("name") or "").lower() == "robots":
            self.meta_robots = attr_dict.get("content") or ""

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False
        elif tag == "h1":
            self._in_h1 = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data.strip()
        elif self._in_h1:
            self.h1 += data.strip()


def crawl(start_url: str, max_pages: int = 100, max_depth: int = 4, timeout: int = 15) -> dict:
    parsed_start = urlparse(start_url)
    base_netloc = parsed_start.netloc.lower()
    robots_url = f"{parsed_start.scheme}://{base_netloc}/robots.txt"

    rp = RobotFileParser()
    robots_res = fetch_page_simple(robots_url, timeout=timeout)
    if robots_res.get("success"):
        rp.parse(robots_res["html"].splitlines())
    else:
        rp.allow_all = True

    visited: set[str] = set()
    queue: deque[tuple[str, int]] = deque([(start_url, 0)])
    pages: list[dict] = []
    errors: list[dict] = []

    while queue and len(visited) < max_pages:
        url, depth = queue.popleft()
        norm_url = url.split("#")[0]
        if norm_url in visited or depth > max_depth:
            continue
        if not rp.can_fetch("*", norm_url):
            continue

        visited.add(norm_url)
        res = fetch_page_simple(norm_url, timeout=timeout)
        if not res.get("success"):
            errors.append({"url": norm_url, "depth": depth, "error": res.get("error"), "status_code": res.get("status_code")})
            continue

        ctype = res.get("content_type", "").lower()
        if "text/html" not in ctype:
            continue

        parser = MetaLinkParser()
        parser.feed(res["html"])
        word_count = len(re.findall(r"\b\w+\b", re.sub(r"<[^>]+>", " ", res["html"])))

        pages.append({
            "url": norm_url,
            "final_url": res.get("final_url"),
            "status_code": res.get("status_code"),
            "depth": depth,
            "title": parser.title[:200],
            "h1": parser.h1[:200],
            "canonical": parser.canonical,
            "meta_robots": parser.meta_robots,
            "word_count_approx": word_count,
        })

        for href in parser.links:
            abs_url = urljoin(norm_url, href).split("#")[0]
            p = urlparse(abs_url)
            if p.scheme in {"http", "https"} and p.netloc.lower() == base_netloc and abs_url not in visited:
                queue.append((abs_url, depth + 1))

    return {
        "start_url": start_url,
        "pages_crawled": len(pages),
        "errors_count": len(errors),
        "pages": pages,
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Bounded BFS SEO crawler")
    parser.add_argument("url", help="Start URL")
    parser.add_argument("--max-pages", type=int, default=100)
    parser.add_argument("--max-depth", type=int, default=4)
    parser.add_argument("--timeout", type=int, default=15)
    parser.add_argument("--output", help="Save JSON summary to file")
    parser.add_argument("--json", action="store_true", help="Print JSON to stdout")
    args = parser.parse_args()

    result = crawl(args.url, max_pages=min(args.max_pages, 500), max_depth=args.max_depth, timeout=args.timeout)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2)
    if args.json or not args.output:
        print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
