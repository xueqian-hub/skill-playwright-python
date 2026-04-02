# Examples

## Default Run

```bash
uv run python scripts/playwright_stealth.py "https://example.com"
```

## Linux: show browser

```bash
HEADLESS=false uv run python scripts/playwright_stealth.py "https://example.com"
```

## Linux: save HTML

```bash
SAVE_HTML=true uv run python scripts/playwright_stealth.py "https://example.com"
```

## Linux: explicit proxy

```bash
PROXY_SERVER=http://127.0.0.1:7890 uv run python scripts/playwright_stealth.py "https://example.com"
```

## Linux: direct connection

```bash
DIRECT_CONNECTION=true uv run python scripts/playwright_stealth.py "https://example.com"
```

## Notes

- Use system proxy by default
- Use `DIRECT_CONNECTION=true` to bypass system proxy
- Use `PROXY_SERVER` when you need a specific proxy endpoint