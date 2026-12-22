"""SEO & AEO (Answer Engine Optimization) Technical Auditor — zero-cost commercial deliverable tool."""
from __future__ import annotations

import json
import re
import sys
import urllib.request
from html.parser import HTMLParser


AI_BOTS = ["GPTBot", "ClaudeBot", "PerplexityBot", "Google-Extended", "OAI-SearchBot"]


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self._in_title = False
        self.meta: dict[str, str] = {}
        self.h1_count = 0
        self.h2_count = 0
        self.json_ld_count = 0
        self._in_ld = False
        self.canonical = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        d = {k.lower(): (v or "") for k, v in attrs}
        t = tag.lower()
        if t == "title":
            self._in_title = True
        elif t == "meta":
            name = (d.get("name") or d.get("property") or "").lower()
            if name and d.get("content"):
                self.meta[name] = d["content"]
        elif t == "link" and d.get("rel", "").lower() == "canonical":
            self.canonical = d.get("href", "")
        elif t == "h1":
            self.h1_count += 1
        elif t == "h2":
            self.h2_count += 1
        elif t == "script" and d.get("type", "").lower() == "application/ld+json":
            self.json_ld_count += 1

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "title":
            self._in_title = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data.strip()


def fetch_text(url: str) -> tuple[str, int]:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Qyxel-SEO-AEO-Audit)"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return r.read().decode("utf-8", errors="replace"), r.status


def audit_url(base_url: str) -> dict:
    base = base_url.rstrip("/")
    html, status = fetch_text(base)
    p = PageParser()
    p.feed(html)

    robots_status = None
    blocked_ai_bots: list[str] = []
    try:
        robots_txt, robots_status = fetch_text(f"{base}/robots.txt")
        for bot in AI_BOTS:
            if re.search(rf"User-agent:\s*{re.escape(bot)}[\s\S]{{0,120}}Disallow:\s*/\s*$", robots_txt, re.I | re.M):
                blocked_ai_bots.append(bot)
    except Exception:
        robots_status = 404

    return {
        "url": base,
        "http_status": status,
        "title": p.title[:120],
        "has_meta_description": "description" in p.meta,
        "has_og_title": "og:title" in p.meta,
        "has_canonical": bool(p.canonical),
        "h1_count": p.h1_count,
        "h2_count": p.h2_count,
        "json_ld_schemas": p.json_ld_count,
        "robots_txt_status": robots_status,
        "blocked_ai_bots": blocked_ai_bots,
        "aeo_ready": p.json_ld_count > 0 and not blocked_ai_bots and p.h1_count >= 1,
    }


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "https://battle.training"
    print(json.dumps(audit_url(target), indent=2, ensure_ascii=False))
