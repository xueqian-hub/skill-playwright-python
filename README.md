# Playwright Scraper Skill

[中文文档](README_ZH.md) | English

A Python Playwright scraping skill for dynamic websites and some targets protected by Cloudflare or basic anti-bot checks.

> Installation: see [INSTALL.md](INSTALL.md)
> Full documentation: see [SKILL.md](SKILL.md)
> Examples: see [examples/README.md](examples/README.md)

## Features

- Python-only implementation
- One maintained script: `scripts/playwright_stealth.py`
- Mobile User-Agent and stealth-oriented browser setup
- Screenshot and optional HTML saving
- System proxy support with direct/proxy override options
- JSON output with success and failure diagnostics

## Quick Start

### Setup

```bash
cd skill-playwright-python
python -m venv .venv
uv sync
```

### Run

```bash
uv run python scripts/playwright_stealth.py "https://example.com"
```

### Linux Example

```bash
HEADLESS=false uv run python scripts/playwright_stealth.py "https://example.com"
```

## Environment Variables

```bash
WAIT_TIME=10000 uv run python scripts/playwright_stealth.py "https://example.com"
SAVE_HTML=true uv run python scripts/playwright_stealth.py "https://example.com"
DIRECT_CONNECTION=true uv run python scripts/playwright_stealth.py "https://example.com"
PROXY_SERVER=http://127.0.0.1:7890 uv run python scripts/playwright_stealth.py "https://example.com"
```

## Proxy Strategy

1. `DIRECT_CONNECTION=true` forces a direct connection.
2. Otherwise, `PROXY_SERVER` uses an explicit proxy.
3. Otherwise, the script follows system proxy settings.
4. If no system proxy exists, Chromium connects directly.

## Output

The script prints JSON with fields such as `title`, `url`, `responseStatus`, `navigationError`, `screenshot`, `elapsedSeconds`, and `success`.

## Limitations

- Not a full anti-detection stack
- May still fail on sites with CAPTCHA, login requirements, fingerprinting, or behavioral risk controls
- Proxy rotation, cookie persistence, and CAPTCHA solving are not implemented

## File Structure

```text
skill-playwright-python/
├── scripts/
│   └── playwright_stealth.py
├── examples/
│   └── README.md
├── SKILL.md
├── INSTALL.md
├── README.md
├── README_ZH.md
├── CONTRIBUTING.md
├── CHANGELOG.md
├── pyproject.toml
└── _meta.json
```