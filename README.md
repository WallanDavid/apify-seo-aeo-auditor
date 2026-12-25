# SEO, GEO & AEO Technical Site Auditor (Apify Actor + MCP Server)

Audit any public HTTP(S) URL for **Search Engine Optimization (SEO)**, **Generative Engine Optimization (GEO)**, and **Answer Engine Optimization (AEO)** readiness — including AI crawler permissions in `robots.txt`, structured data (`JSON-LD` / Schema.org), OpenGraph, canonical tags, and heading hierarchy.

Designed for **AI agents, SEO agencies, SaaS growth teams, and automated QA pipelines**. Pay only for URLs successfully fetched and audited (**$0.01 USD per URL**, HTTP 200 only).

---

## Why Use This Actor?

Modern search traffic increasingly comes from **AI answer engines** (ChatGPT Search, Claude, Perplexity, Google AI Overviews). A single misconfigured `robots.txt` rule or missing `JSON-LD` block can silently block your site from AI citations.

This Actor gives you a **fast, deterministic, JSON-ready audit** (~0.6 s per URL, no headless browser bloat, minimal compute cost):

* **AI Crawler Access Check (`/robots.txt`)**: detects `Disallow: /` blocks for `GPTBot`, `ClaudeBot`, `PerplexityBot`, `Google-Extended`, and `OAI-SearchBot`.
* **Structured Data (`JSON-LD` / Schema.org)**: counts `application/ld+json` blocks critical for rich results and LLM grounding.
* **Technical SEO Signals**: checks HTTP status, `<title>`, `<meta name="description">`, `og:title` (OpenGraph), `<link rel="canonical">`, `<h1>` and `<h2>` counts.
* **Actionable Verdict**: returns `aeo_ready: true | false` for immediate CI/CD gates, spreadsheets, or agent workflows.

---

## Input Example

```json
{
  "urls": [
    "https://example.com",
    "https://your-saas-site.com"
  ]
}
```

## Output Example

```json
{
  "url": "https://example.com",
  "http_status": 200,
  "title": "Example Domain",
  "has_meta_description": true,
  "has_og_title": true,
  "has_canonical": true,
  "h1_count": 1,
  "h2_count": 3,
  "json_ld_schemas": 1,
  "robots_txt_status": 200,
  "blocked_ai_bots": [],
  "aeo_ready": true
}
```

---

## Pricing (Pay-Per-Event)

* **`page-audited` — `$0.01 USD` per URL**
* Charged **only** when a target URL returns `HTTP 200` and completes analysis.
* Failed/unreachable URLs return an error record and are **not** charged.

---

## API Usage (REST / curl)

```bash
curl -X POST "https://api.apify.com/v2/acts/wallandavid~seo-aeo-auditor/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"urls": ["https://example.com"]}'
```

---

## MCP Server Integration (Claude, Cursor, ChatGPT, n8n)

This Actor works directly with **Apify's hosted MCP Server** — connect your AI coding assistant or agent runtime to run live SEO/GEO/AEO audits as a tool:

```json
{
  "mcpServers": {
    "apify-seo-aeo-auditor": {
      "url": "https://mcp.apify.com/?actors=wallandavid/seo-aeo-auditor",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

Once connected, prompt your agent:
> *"Run `wallandavid/seo-aeo-auditor` on `https://example.com` and tell me whether GPTBot, ClaudeBot, and PerplexityBot are blocked or if JSON-LD schema is missing."*

---

## Keywords & Use Cases

SEO audit · AEO audit · GEO audit · Answer Engine Optimization · Generative Engine Optimization · AI crawler checker · `robots.txt` validator · `GPTBot` · `ClaudeBot` · `PerplexityBot` · `OAI-SearchBot` · `Google-Extended` · JSON-LD schema checker · OpenGraph checker · canonical tag checker · MCP SEO tool · technical SEO API.

## Limitations

* Inspects raw HTML and `/robots.txt` only (does not execute client-side JavaScript).
* Does not replace full Lighthouse/Core Web Vitals browser timing audits.
* Audits public HTTP(S) pages only — please respect target sites' terms and rate limits.
