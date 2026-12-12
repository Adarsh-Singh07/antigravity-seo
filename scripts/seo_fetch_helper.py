"""Shared SSRF-safe fetch helper for claude-seo scripts."""
from __future__ import annotations

import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("seo_fetch", Path(__file__).with_name("seo-fetch.py"))
_mod = importlib.util.module_from_spec(_spec)  # type: ignore[arg-type]
assert _spec and _spec.loader
_spec.loader.exec_module(_mod)

fetch_page_simple = _mod.fetch_page
