---
name: skill-playwright-python
description: Python Playwright web scraping skill
metadata:
	version: 1.1.0
	author: taoxueqian
---

# Playwright Scraper Skill

A Python Playwright scraping skill for dynamic websites and some targets protected by Cloudflare or basic anti-bot checks.

The current Python entry script is [scripts/playwright_stealth.py](scripts/playwright_stealth.py).

---

## Use Cases

| Target Website | Recommended Method | Script |
|---|---|---|
| Regular dynamic websites | Python Playwright | `scripts/playwright_stealth.py` |
| Websites with Cloudflare or basic anti-bot protection | Python Playwright | `scripts/playwright_stealth.py` |

Notes:
- This script is the only Python implementation in this repository.
- Success rate depends on site defenses, network environment, proxy quality, region, and account state.
- Avoid claims such as "all sites" or "100% success" because they do not hold up over time.

---

## Installation

### Recommended Setup

```bash
cd skill-playwright-python
python -m venv .venv
uv sync
```

---

## Quick Start

```bash
uv run python scripts/playwright_stealth.py "https://example.com"
```

---

## Features

[scripts/playwright_stealth.py](scripts/playwright_stealth.py) provides the following capabilities:

- Hides common automation signals such as `navigator.webdriver`
- Uses a realistic mobile User-Agent
- Supports screenshot capture
- Supports saving page HTML
- Supports additional wait time before extraction
- Supports system proxy, forced direct connection, and explicit proxy configuration
- Returns a non-zero exit code on navigation failure and outputs JSON results

---

## Environment Variables

| Variable | Description |
|---|---|
| `HEADLESS=false` | Show the browser window |
| `WAIT_TIME=10000` | Set extra wait time in milliseconds |
| `SCREENSHOT_PATH=...` | Set the screenshot output path |
| `SAVE_HTML=true` | Save page HTML |
| `USER_AGENT=...` | Set a custom User-Agent |
| `DIRECT_CONNECTION=true` | Force direct connection without system proxy |
| `PROXY_SERVER=...` | Explicit proxy server, for example `http://127.0.0.1:7890` |
| `PROXY_USERNAME=...` | Proxy username |
| `PROXY_PASSWORD=...` | Proxy password |

Linux shell examples:

```bash
HEADLESS=false uv run python scripts/playwright_stealth.py "https://example.com"
WAIT_TIME=10000 uv run python scripts/playwright_stealth.py "https://example.com"
SAVE_HTML=true uv run python scripts/playwright_stealth.py "https://example.com"
DIRECT_CONNECTION=true uv run python scripts/playwright_stealth.py "https://example.com"
PROXY_SERVER=http://127.0.0.1:7890 uv run python scripts/playwright_stealth.py "https://example.com"
```

---

## Proxy Behavior

The current proxy strategy is:

1. If `DIRECT_CONNECTION=true` is set, force direct connection.
2. Otherwise, if `PROXY_SERVER` is set, use the explicit proxy.
3. Otherwise, follow the system proxy settings.
4. If no system proxy exists, connect directly.

---

## Output

The script outputs JSON. Common fields include:

- `title`
- `url`
- `htmlLength`
- `contentPreview`
- `cloudflare`
- `responseStatus`
- `navigationError`
- `screenshot`
- `htmlFile`
- `data`
- `elapsedSeconds`
- `success`

---

## Troubleshooting

### Navigation fails with `ERR_TUNNEL_CONNECTION_FAILED`

Possible causes:
- System proxy is unavailable
- VPN or local proxy is not running
- Proxy rules do not cover the target domain

Suggested actions:
1. Check the system proxy settings.
2. If you do not need a proxy, try `DIRECT_CONNECTION=true`.
3. If you do need a proxy, set `PROXY_SERVER` explicitly.

### The result shows `chrome-error://chromewebdata/`

This usually means the browser opened an internal error page, not that scraping succeeded. Check the network, system proxy, or explicit proxy configuration first.

---

## References

- [Playwright Official Documentation](https://playwright.dev/)
- [README.md](README.md)
- [README_ZH.md](README_ZH.md)
- [INSTALL.md](INSTALL.md)
