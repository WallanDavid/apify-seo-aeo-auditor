"""Tests for Apify SEO/AEO Auditor Actor."""
from __future__ import annotations

import asyncio
from unittest.mock import patch

import actor_main


def test_run_actor_charges_only_on_200() -> None:
    charged: list[tuple[str, int]] = []

    async def fake_charge(name: str, count: int) -> None:
        charged.append((name, count))

    def fake_audit(url: str) -> dict:
        if "fail" in url:
            raise RuntimeError("network error")
        return {"url": url, "http_status": 200, "aeo_ready": True}

    with patch.object(actor_main, "audit_url", side_effect=fake_audit):
        out = asyncio.run(actor_main.run_actor(["https://ok.example", "https://fail.example"], charge_fn=fake_charge))

    assert len(out) == 2
    assert out[0]["aeo_ready"] is True
    assert "error" in out[1]
    assert charged == [("page-audited", 1)]
