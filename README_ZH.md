# Playwright Scraper Skill

[English](README.md) | 中文文档

这是一个基于 Python Playwright 的网页抓取 Skill，适用于动态网页，以及部分带 Cloudflare 或基础反爬保护的网站。

> 安装说明：见 [INSTALL.md](INSTALL.md)
> 完整文档：见 [SKILL.md](SKILL.md)
> 使用示例：见 [examples/README.md](examples/README.md)

## 特性

- 纯 Python 实现
- 只维护一个脚本：`scripts/playwright_stealth.py`
- 使用移动端 User-Agent 和 Stealth 风格浏览器初始化
- 支持截图和可选 HTML 保存
- 支持系统代理，并可强制直连或显式代理
- 输出包含成功/失败状态和诊断信息的 JSON

## 快速开始

### 安装

```bash
cd skill-playwright-python
python -m venv .venv
uv sync
```

### 运行

```bash
uv run python scripts/playwright_stealth.py "https://example.com"
```

### Linux 示例

```bash
HEADLESS=false uv run python scripts/playwright_stealth.py "https://example.com"
```

## 常用环境变量

```bash
WAIT_TIME=10000 uv run python scripts/playwright_stealth.py "https://example.com"
SAVE_HTML=true uv run python scripts/playwright_stealth.py "https://example.com"
DIRECT_CONNECTION=true uv run python scripts/playwright_stealth.py "https://example.com"
PROXY_SERVER=http://127.0.0.1:7890 uv run python scripts/playwright_stealth.py "https://example.com"
```

## 代理策略

1. 设置 `DIRECT_CONNECTION=true` 时，强制直连。
2. 否则如果设置了 `PROXY_SERVER`，使用显式代理。
3. 否则跟随系统代理设置。
4. 如果系统没有代理，则直接连接。

## 输出

脚本会输出 JSON，常见字段包括 `title`、`url`、`responseStatus`、`navigationError`、`screenshot`、`elapsedSeconds` 和 `success`。

## 已知边界

- 不是完整的反检测方案
- 在验证码、登录态、设备指纹或高级风控站点上仍可能失败
- 尚未实现代理池、Cookie 持久化和验证码处理