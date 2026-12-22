"""Apify Pay-Per-Event wrapper reusing seo_aeo_auditor.py."""
from __future__ import annotations

import asyncio
import os
import sys
from pathlib import Path

# Reuse existing seo_aeo_auditor module locally or bundled
_LOCAL_AGENTS = Path(__file__).resolve().parents[1] / "agents"
if _LOCAL_AGENTS.exists():
    sys.path.insert(0, str(_LOCAL_AGENTS))

from seo_aeo_auditor import audit_url  # noqa: E402


async def run_actor(urls: list[str], charge_fn=None) -> list[dict]:
    results: list[dict] = []
    for raw in urls:
        url = (raw or "").strip()
        if not url:
            continue
        try:
            report = audit_url(url)
            results.append(report)
            if charge_fn is not None and report.get("http_status") == 200:
                await charge_fn("page-audited", 1)
        except Exception as exc:
            results.append({"url": url, "error": str(exc), "aeo_ready": False})
    return results


async def main() -> None:
    from apify import Actor

    async with Actor:
        inp = await Actor.get_input() or {}
        urls = inp.get("urls") or ["https://example.com"]
        is_paying = os.environ.get("APIFY_USER_IS_PAYING", "false").lower() == "true"

        async def charge_event(event_name: str, count: int) -> None:
            if is_paying or hasattr(Actor, "charge"):
                await Actor.charge(event_name=event_name, count=count)

        reports = await run_actor(urls, charge_fn=charge_event)
        for rep in reports:
            await Actor.push_data(rep)


if __name__ == "__main__":
    asyncio.run(main())
