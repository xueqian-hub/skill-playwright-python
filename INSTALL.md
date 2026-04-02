# Installation Guide

## Quick Installation

### 1. Enter the Project Directory

```bash
cd skill-playwright-python
```

### 2. Create and Activate a Virtual Environment

```bash
python -m venv .venv
```

### 3. Install Dependencies

```bash
uv sync
```

### 4. Verify the Installation

```bash
uv run python scripts/playwright_stealth.py "https://example.com"
```

If the script prints JSON and saves a screenshot successfully, the installation is working.

## OpenClaw Usage

If you use OpenClaw, place this repository in your skills directory and invoke the script through the skill documentation in [SKILL.md](SKILL.md).

## Common Issues

```bash
DIRECT_CONNECTION=true uv run python scripts/playwright_stealth.py "https://example.com"
PROXY_SERVER=http://127.0.0.1:7890 uv run python scripts/playwright_stealth.py "https://example.com"
```

## System Requirements

- Python 3.12 or newer
- Linux shell examples are used throughout this documentation
- Chromium browser installed through Playwright
- Enough disk space for Playwright browser binaries

## Next Steps

- Read [README.md](README.md) for quick usage
- Read [SKILL.md](SKILL.md) for full skill documentation
- Read [examples/README.md](examples/README.md) for command examples
