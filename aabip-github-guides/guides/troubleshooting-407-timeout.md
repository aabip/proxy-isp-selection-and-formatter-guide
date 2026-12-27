# 代理报错 407 鉴权失败、连接超时与密码特殊字符 URL 转义排错手册（速查版）

> **完整图文与详细配置步骤**：[https://aabip.com/docs/troubleshooting-407-timeout.html](https://aabip.com/docs/troubleshooting-407-timeout.html)
> 本文为 GitHub 速查版（Cheat Sheet），提炼了核心对照表、关键步骤与可直接运行的代码片段。

**核心摘要**：针对代理使用中最常见的 407 Proxy Authentication Required、Connection timed out、SSL 握手失败与特殊字符解析异常，提供 3 分钟定位根因的逐条排错指南。

---

## 一、常见报错代码一表秒查

| 报错关键词 | 真实含义 | 90% 概率的直接原因与解法 |
| :--- | :--- | :--- |
| **`407 Proxy Authentication Required`** | 代理网关已连通，但**身份认证失败** | 用户名/密码输错、前后多空格、密码含特殊字符未 URL 转义，或动态流量余额已用完 |
| **`Connection timed out` / `ETIMEDOUT`** | 根本没连上代理端口 | 填错了 IP/端口、把 HTTP 端口填到了 SOCKS5（或反之）、本地防火墙拦截或跨境链路拥塞 |
| **`Connection refused` / `ECONNREFUSED`** | 对端拒绝连接 | 端口号填错，或本地客户端（如 v2rayN `10808` 端口）未启动 |
| **`Could not resolve host`** | 域名解析失败 | 代理 URL 里的密码含 `@` 未转义，导致程序把密码后半段误认成了主机域名 |
| **`Unsupported proxy scheme` / `Missing SOCKS`** | 客户端或代码库不支持该协议 | Python 需装 `pip install "requests[socks]"`；Chrome 插件请改用 `HTTP` 协议 |

## 二、30 秒终极定位法：绕过所有软件，用 `curl` 直测

当指纹浏览器、插件或代码连不上时，最忌讳盲目反复改软件设置。打开 Windows CMD / PowerShell 或 macOS 终端，执行下面两条命令之一，**3 秒就能分清是“代理本身问题”还是“软件配置问题”**：

```text
# 测试 1：使用 -U 传账密测试 HTTP 代理（-U 参数会自动避免 URL 特殊字符解析坑）
curl -v --max-time 15 -x http://198.51.100.10:12321 -U "您的用户名:您的密码" https://ipinfo.io/json

# 测试 2：测试 SOCKS5 代理（远程解析 DNS）
curl -v --max-time 15 --socks5-hostname 198.51.100.10:12322 -U "您的用户名:您的密码" https://ipinfo.io/json
```

- 如果 `curl` **成功返回了海外 IP 的 JSON**：说明安桥智联代理 100% 正常，问题一定出在您的业务软件设置上（重点查软件内的协议类型、端口和密码转义）。
- 如果 `curl` 也返回 `407`：核对控制台密码是否复制完整，以及订单是否处于活跃有效状态。
- 如果 `curl` 一直卡在 `Trying 198.51.100.10...` 直到超时：检查本地网络是否能访问海外 IP，或尝试切换网络（如切换手机热点对比测试）。

## 三、密码特殊字符 URL 转义速查表

在拼接 `http://用户名:密码@IP:端口` 时，只要密码里包含下面任何符号，就必须替换成右侧编码（或直接使用我们的 [免费代理格式一键批量转换器](https://aabip.com/docs/proxy-formatter.html) 自动转义）：

| 原始特殊字符 | URL 标准转义编码 | 示例 |
| :--- | :--- | :--- |
| **`@`** | **`%40`** | `Pass@123` → `Pass%40123` |
| **`#`** | **`%23`** | `Key#88` → `Key%2388` |
| **`:`** | **`%3A`** | `Ab:cd` → `Ab%3Acd` |
| **`%`** | **`%25`** | `100%ok` → `100%25ok` |
| **`/`** | **`%2F`** | `a/b` → `a%2Fb` |
| **`?`** | **`%3F`** | `x?y` → `x%3Fy` |
| **`&`** | **`%26`** | `m&n` → `m%26n` |

## 常见问题速查

- **Q：控制台显示服务是“运行中”，但所有软件都报 407 怎么办？**  
  A：407 明确代表「已经连上了代理服务器，但对方拒绝了您的用户名或密码」。请 100% 核对账号密码大小写、检查首尾是否粘进了看不见的空格，以及在代码/URL 里是否对 @ # : % 等符号做了 URL 转义。
- **Q：为什么刚才还能用，突然全部超时（Timed out）？**  
  A：先检查 3 点：① 登录控制台看订单是否已到期暂停或动态流量包是否耗尽；② 检查本地电脑是否同时开了另一款全局代理软件造成端口冲突；③ 用本文的 curl 命令测试是全网断连还是仅个别目标网站屏蔽了访问。

---

### 相关工具与完整资源
- **阅读本篇完整图文版**：[代理报错 407 鉴权失败、连接超时与密码特殊字符 URL 转义排错手册](https://aabip.com/docs/troubleshooting-407-timeout.html)
- **免费纯本地格式转换器**：[代理格式一键批量转换](https://aabip.com/docs/proxy-formatter.html)（零上传，自动转义特殊字符）
- **全部 37 篇实战手册**：[安桥智联（AAB）技术文档中心](https://aabip.com/docs/)
- **透明 ISP 节点选配**：[全球原生静态住宅与动态代理](https://app.aabip.com/proxies.php)
