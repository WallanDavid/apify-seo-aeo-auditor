"""Release-gate tests for Apify SEO/AEO Auditor Actor."""
from __future__ import annotations

import asyncio
from unittest.mock import patch

import actor_main
import seo_aeo_auditor


def test_run_actor_charges_only_on_200() -> None:
    charged: list[tuple[str, int]] = []

    async def fake_charge(name: str, count: int) -> None:
        charged.append((name, count))

    def fake_audit(url: str) -> dict:
        if "fail" in url:
            raise RuntimeError("network error")
        if "notfound" in url:
            return {"url": url, "http_status": 404, "aeo_ready": False}
        return {"url": url, "http_status": 200, "aeo_ready": True}

    with patch.object(actor_main, "audit_url", side_effect=fake_audit):
        out = asyncio.run(
            actor_main.run_actor(
                ["https://ok.example", "https://fail.example", "https://notfound.example"],
                charge_fn=fake_charge,
            )
        )

    assert len(out) == 3
    assert out[0]["aeo_ready"] is True
    assert "error" in out[1]
    assert out[2]["http_status"] == 404
    assert charged == [("page-audited", 1)]


def test_audit_url_detects_blocked_ai_bots_and_json_ld() -> None:
    html = (
        "<html><head><title>Demo</title><meta name='description' content='desc'>"
        "<meta property='og:title' content='Demo'><link rel='canonical' href='https://ok.example'>"
        "<script type='application/ld+json'>{\"@type\":\"WebSite\"}</script></head>"
        "<body><h1>Main</h1><h2>Sub</h2></body></html>"
    )
    robots = "User-agent: GPTBot\nDisallow: /\n\nUser-agent: ClaudeBot\nAllow: /\n"

    def fake_fetch(url: str):
        if url.endswith("/robots.txt"):
            return robots, 200
        return html, 200

    with patch.object(seo_aeo_auditor, "fetch_text", side_effect=fake_fetch):
        rep = seo_aeo_auditor.audit_url("https://ok.example")

    assert rep["http_status"] == 200
    assert rep["json_ld_schemas"] == 1
    assert rep["blocked_ai_bots"] == ["GPTBot"]
    assert rep["aeo_ready"] is False
