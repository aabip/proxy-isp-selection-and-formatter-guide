# Python Requests 与 Playwright 接入住宅代理教程（含鉴权与自动轮换代码）（速查版）

> **完整图文与详细配置步骤**：[https://aabip.com/docs/python-requests-playwright-proxy.html](https://aabip.com/docs/python-requests-playwright-proxy.html)
> 本文为 GitHub 速查版（Cheat Sheet），提炼了核心对照表、关键步骤与可直接运行的代码片段。

**核心摘要**：提供经过实测可直接复制运行的 Python requests、httpx 与 Playwright 代理集成代码，涵盖密码特殊字符 URL 转义、SOCKS5 远程 DNS、超时重试与动态住宅轮换实战。

---

## 一、环境依赖安装

```text
# 仅使用 requests（含 SOCKS5 支持）
pip install "requests[socks]"

# 如需浏览器自动化（Playwright）
pip install playwright
playwright install chromium
```

## 二、Python `requests` 实战代码（HTTP 与 SOCKS5h 通用）

下方代码已内置 **`quote()` 特殊字符转义**、**连接/读取双超时控制** 与 **`socks5h://` 远程 DNS 解析**，直接把顶部 4 个变量换成您的真实凭证即可运行：

```text
from urllib.parse import quote
import requests

HOST = "198.51.100.10"
PORT = "12321"          # HTTP 端口（若走 SOCKS5 请换成对应 SOCKS5 端口）
USER = "your_username"
PASS = "your_p@ss#word" # 含特殊字符也能自动安全转义

# 方式 1：HTTP 代理（最通用，零额外协议开销）
proxy_http = f"http://{quote(USER, safe='')}:{quote(PASS, safe='')}@{HOST}:{PORT}"

# 方式 2：SOCKS5 代理（注意使用 socks5h:// 让代理端解析 DNS，防止本地 DNS 泄漏）
# proxy_socks5 = f"socks5h://{quote(USER, safe='')}:{quote(PASS, safe='')}@{HOST}:{PORT}"

proxies = {
    "http": proxy_http,
    "https": proxy_http,
}

try:
    # timeout=(连接超时秒数, 读取超时秒数)，务必设置防止爬虫假死
    resp = requests.get("https://ipinfo.io/json", proxies=proxies, timeout=(8, 15))
    resp.raise_for_status()
    data = resp.json()
    print(f"连接成功！出口 IP: {data.get('ip')} | 地区: {data.get('country')}-{data.get('city')} | ISP: {data.get('org')}")
except requests.exceptions.ProxyError as e:
    print("代理认证或链路异常（常见为 407 密码错误或端口不匹配）:", e)
except requests.exceptions.Timeout:
    print("请求超时，请检查网络连通性或适当增大 timeout")
```

## 三、Playwright 浏览器自动化接入（推荐生产写法）

Playwright 支持在 `proxy` 字典里**分开传入 `server`、`username`、`password`**，既不需要手动转义密码，又能避免把账号密码暴露在启动参数中：

```text
from playwright.sync_api import sync_playwright

PROXY_CONFIG = {
    "server": "http://198.51.100.10:12321",  # 优先使用 http:// 兼容性最稳
    "username": "your_username",
    "password": "your_p@ss#word",
}

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    # 在 context 级别挂载代理，便于同一浏览器实例下并发隔离多个独立会话
    context = browser.new_context(
        proxy=PROXY_CONFIG,
        locale="en-US",
        timezone_id="America/Los_Angeles",
    )
    page = context.new_page()
    page.goto("https://ipinfo.io/json", timeout=20000)
    print(page.inner_text("body"))
    context.close()
    browser.close()
```

- **连接池复用 vs 动态换 IP**：使用安桥智联 **动态住宅代理** 时，每次新建 TCP 连接可获得轮换住宅 IP；如果您在 `requests.Session()` 中开启了 HTTP Keep-Alive，同一连接可能会复用同一个出口。若需要强制每次请求都换新 IP，请在请求头中加入 `...
- **合理控制重试与退避**：遇到偶发 `502/503` 或超时，使用指数退避（等待 1s → 2s → 4s）重试最多 3 次即可，避免死循环打爆流量包。

## 常见问题速查

- **Q：用 Python requests 走 SOCKS5 报错 "Missing dependencies for SOCKS support" 怎么办？**  
  A：这是因为默认的 requests 库不包含 SOCKS 驱动。执行 `pip install "requests[socks]"`（内部会安装 PySocks）即可立即解决。
- **Q：为什么 Playwright 传入带账号密码的 socks5:// 代理会直接报错？**  
  A：Chromium 内核底层限制导致 Playwright 对需要账号密码认证的 SOCKS5 代理兼容性不佳。在 Playwright 中请直接传入 `http://host:port` 并单独提供 `username` 和 `password` 字段，稳定性 100%。
- **Q：密码里有 @、#、: 符号导致 urllib 解析失败怎么处理？**  
  A：务必用标准库 `urllib.parse.quote(password, safe="")` 对用户名和密码进行 URL 编码后再拼接到代理 URL 中，本文下方所有示例代码均已内置该安全处理。

---

### 相关工具与完整资源
- **阅读本篇完整图文版**：[Python Requests 与 Playwright 接入住宅代理教程（含鉴权与自动轮换代码）](https://aabip.com/docs/python-requests-playwright-proxy.html)
- **免费纯本地格式转换器**：[代理格式一键批量转换](https://aabip.com/docs/proxy-formatter.html)（零上传，自动转义特殊字符）
- **全部 37 篇实战手册**：[安桥智联（AAB）技术文档中心](https://aabip.com/docs/)
- **透明 ISP 节点选配**：[全球原生静态住宅与动态代理](https://app.aabip.com/proxies.php)
