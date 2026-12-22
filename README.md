# SEO & AEO Technical Site Auditor (Apify Pay-Per-Event Actor)

Audits any public HTTP(S) URL for **SEO** and **Answer Engine Optimization (AEO)** readiness:
- Checks `/robots.txt` for AI crawlers (`GPTBot`, `ClaudeBot`, `PerplexityBot`, `Google-Extended`, `OAI-SearchBot`)
- Counts `application/ld+json` JSON-LD schemas
- Verifies `<meta name="description">`, `og:title`, `<link rel="canonical">`, `<h1>` and `<h2>` counts
- Outputs a structured JSON report with `aeo_ready: true|false`

Pricing: **Pay-Per-Event** (`$0.01 USD` per successfully audited URL).
