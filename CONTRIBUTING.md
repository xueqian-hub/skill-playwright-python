# Contributing

Thank you for contributing to this repository.

## Development Setup

```bash
python -m venv .venv
uv sync
```

## Contribution Scope

- Keep the repository Python-only unless there is a strong reason to add another runtime
- Update [SKILL.md](SKILL.md), [README.md](README.md), or [INSTALL.md](INSTALL.md) when behavior changes
- Keep examples aligned with `uv run python scripts/playwright_stealth.py`
- Avoid making claims such as "works for all sites" or "100% success"

## Pull Request Checklist

- Document user-facing behavior changes
- Keep command examples aligned with the Linux-style documentation in this repository
- Do not rename or replace the main script unless explicitly required
- Include troubleshooting notes when fixing network or proxy issues
