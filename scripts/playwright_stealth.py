#!/usr/bin/env python3
"""
Playwright Stealth Scraper
适用：有 Cloudflare 或反爬保护的网站
速度：中等（5-10 秒）
反爬能力：中（隐藏自动化、真实 UA）

Usage: python scripts/playwright-stealth.py <URL>

环境变量：
- HEADLESS=false        显示浏览器
- WAIT_TIME=10000       等待时间（毫秒）
- SCREENSHOT_PATH=...   截图路径
- SAVE_HTML=true        保存 HTML
- USER_AGENT=...        自定义 User-Agent
- DIRECT_CONNECTION=true 强制直连，不使用系统代理
- PROXY_SERVER=...      显式指定代理，例如 http://127.0.0.1:7890
- PROXY_USERNAME=...    代理用户名
- PROXY_PASSWORD=...    代理密码
"""

from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

from playwright.sync_api import Error, sync_playwright


DEFAULT_UA = (
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 "
    "Mobile/15E148 Safari/604.1"
)


def parse_bool_env(name: str, default: bool) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


def build_proxy_config() -> tuple[dict[str, str] | None, bool, bool]:
    direct_connection = parse_bool_env("DIRECT_CONNECTION", False)
    if direct_connection:
        return None, True, False

    proxy_server = os.getenv("PROXY_SERVER")
    if not proxy_server:
        return None, False, True

    proxy: dict[str, str] = {"server": proxy_server}
    username = os.getenv("PROXY_USERNAME")
    password = os.getenv("PROXY_PASSWORD")
    if username:
        proxy["username"] = username
    if password:
        proxy["password"] = password
    return proxy, False, False


def main() -> int:
    if len(sys.argv) < 2:
        print("❌ 请提供 URL", file=sys.stderr)
        print("用法: python scripts/playwright-stealth.py <URL>", file=sys.stderr)
        return 1

    url = sys.argv[1]
    wait_time = int(os.getenv("WAIT_TIME", "5000"))
    headless = parse_bool_env("HEADLESS", True)
    screenshot_path = os.getenv(
        "SCREENSHOT_PATH", f"./screenshot-{int(time.time() * 1000)}.png"
    )
    save_html = parse_bool_env("SAVE_HTML", False)
    user_agent = os.getenv("USER_AGENT", DEFAULT_UA)
    proxy_config, direct_connection, use_system_proxy = build_proxy_config()

    print("🕷️  启动 Playwright Stealth 爬虫...")
    print(f"🔒 反爬模式: {'无头' if headless else '有头'}")
    if direct_connection:
        print("🌐 网络模式: 强制直连")
    elif proxy_config:
        print(f"🌐 网络模式: 使用代理 {proxy_config['server']}")
    elif use_system_proxy:
        print("🌐 网络模式: 跟随系统代理，无系统代理则直连")

    start_time = time.time()
    result: dict[str, object] = {}
    navigation_error: str | None = None
    response_status: int | None = None

    launch_args = [
        "--no-sandbox",
        "--disable-setuid-sandbox",
        "--disable-blink-features=AutomationControlled",
        "--disable-features=IsolateOrigins,site-per-process",
    ]
    if direct_connection:
        launch_args.append("--no-proxy-server")

    launch_options: dict[str, object] = {
        "headless": headless,
        "args": launch_args,
    }
    if proxy_config:
        launch_options["proxy"] = proxy_config

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(**launch_options)

        try:
            context = browser.new_context(
                user_agent=user_agent,
                locale="zh-HK",
                viewport={"width": 375, "height": 812},
                extra_http_headers={
                    "Accept-Language": "zh-HK,zh-TW;q=0.9,zh;q=0.8,en;q=0.7",
                    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
                },
            )

            context.add_init_script(
                """
                Object.defineProperty(navigator, 'webdriver', {
                    get: () => false,
                });

                window.chrome = { runtime: {} };

                const originalQuery = window.navigator.permissions.query;
                window.navigator.permissions.query = (parameters) => (
                    parameters.name === 'notifications'
                        ? Promise.resolve({ state: Notification.permission })
                        : originalQuery(parameters)
                );
                """
            )

            page = context.new_page()

            print(f"📱 导航到: {url}")
            try:
                response = page.goto(
                    url,
                    wait_until="domcontentloaded",
                    timeout=30000,
                )
                response_status = response.status if response else None
                if response_status is not None:
                    print(f"📡 HTTP Status: {response_status}")
                    if response_status == 403:
                        print("⚠️  收到 403，但继续尝试...")
                else:
                    print("⚠️  未获取 HTTP 响应状态")
            except Error as exc:
                navigation_error = str(exc)
                print(f"❌ 导航失败: {navigation_error}", file=sys.stderr)

            print(f"⏳ 等待 {wait_time}ms 让内容加载...")
            page.wait_for_timeout(wait_time)

            cloudflare = page.evaluate(
                """
                () => {
                    return document.body.innerText.includes('Checking your browser') ||
                           document.body.innerText.includes('Just a moment') ||
                           document.querySelector('iframe[src*="challenges.cloudflare.com"]') !== null;
                }
                """
            )

            if cloudflare:
                print("🛡️  检测到 Cloudflare 挑战，额外等待 10 秒...")
                page.wait_for_timeout(10000)

            result = page.evaluate(
                """
                () => {
                    return {
                        title: document.title,
                        url: window.location.href,
                        htmlLength: document.documentElement.outerHTML.length,
                        contentPreview: document.body.innerText.substring(),
                    };
                }
                """
            )
            result["cloudflare"] = cloudflare
            result["responseStatus"] = response_status
            result["navigationError"] = navigation_error

            page_url = str(result.get("url") or "")
            browser_error_page = page_url.startswith("chrome-error://")
            navigation_failed = navigation_error is not None or browser_error_page
            if browser_error_page and navigation_error is None:
                navigation_error = "浏览器打开了错误页，通常是代理、VPN 或网络连接异常"
                result["navigationError"] = navigation_error

            try:
                page.screenshot(path=screenshot_path, full_page=False, timeout=10000)
                print(f"📸 截图已保存: {screenshot_path}")
                result["screenshot"] = screenshot_path
            except Error as exc:
                print(f"⚠️  截图失败: {exc}")
                result["screenshot"] = None

            if save_html:
                html_path = str(Path(screenshot_path).with_suffix(".html"))
                html = page.content()
                Path(html_path).write_text(html, encoding="utf-8")
                print(f"📄 HTML 已保存: {html_path}")
                result["htmlFile"] = html_path

            custom_data = page.evaluate(
                """
                () => {
                    const links = Array.from(document.querySelectorAll('a[href*="tid="]'))
                        .slice(0, 10)
                        .map((anchor) => ({
                            text: anchor.innerText.trim().substring(0, 100),
                            href: anchor.href,
                        }));

                    return { links };
                }
                """
            )
            result["data"] = custom_data
            result["elapsedSeconds"] = f"{time.time() - start_time:.2f}"
            result["success"] = not navigation_failed

            if navigation_failed:
                print("\n❌ 爬取失败：未成功加载目标页面", file=sys.stderr)
                if "ERR_TUNNEL_CONNECTION_FAILED" in (navigation_error or ""):
                    print(
                        "建议：检查系统代理设置，或使用 DIRECT_CONNECTION=true 强制直连，"
                        "或通过 PROXY_SERVER 显式指定可用代理。",
                        file=sys.stderr,
                    )
            else:
                print("\n✅ 爬取完成！")
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 2 if navigation_failed else 0
        finally:
            browser.close()


if __name__ == "__main__":
    raise SystemExit(main())