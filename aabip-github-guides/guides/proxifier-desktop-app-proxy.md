# Windows / macOS 使用 Proxifier 给指定桌面软件单独挂载静态住宅代理教程（速查版）

> **完整图文与详细配置步骤**：[https://aabip.com/docs/proxifier-desktop-app-proxy.html](https://aabip.com/docs/proxifier-desktop-app-proxy.html)
> 本文为 GitHub 速查版（Cheat Sheet），提炼了核心对照表、关键步骤与可直接运行的代码片段。

**核心摘要**：不想开全局代理影响整台电脑？手把手教你用 Proxifier 在 Windows 或 macOS 上只让指定桌面程序（如直播推流工具、独立客户端或采集软件）走静态住宅 SOCKS5 代理，并开启远程 DNS 防泄漏。

---

## 二、5 步完成 Proxifier 配置（Windows / macOS 通用）

打开 Proxifier，点击顶部菜单 **「Profile（配置文件）→ Proxy Servers（代理服务器）」** → 点击右侧 **「Add（添加）」**：

1. **添加静态住宅 SOCKS5 代理服务器**
2. **开启远程 DNS 解析（关键防泄漏！）**
3. **添加指定软件的定向规则**
4. **确认默认规则保持直连（不干扰其他软件）**
5. **实时日志验收是否命中**

## 常见问题速查

- **Q：为什么很多桌面软件（比如直播推流工具、某些客户端）明明开了系统代理却还是显示本地 IP？**  
  A：因为 Windows/macOS 的“系统代理”只对遵循系统设置的浏览器（如 Chrome/Edge）有效，大量独立桌面程序会绕过系统代理直接联网。Proxifier 可以在操作系统网络层精准拦截指定 `.exe` 或 `.app` 进程，强行将其流量送入您的静态住宅 SOCKS5 出口。
- **Q：用 Proxifier 会把微信、QQ 和国内网页也变慢吗？**  
  A：不会！这正是 Proxifier 最大的优势：只需把默认规则（Default）设为 `Direct`（直连），只为您勾选的那几个目标软件添加指向静态住宅的规则，其余所有国内软件 100% 走原宽带直连。
- **Q：配置 Proxifier 时最容易漏掉哪一个防泄漏设置？**  
  A：务必进入 `Profile → Name Resolution`（名称解析），勾选 **`Resolve hostnames through proxy`（通过代理远程解析域名）**，否则软件连接海外域名时会先用本地宽带 DNS 解析，造成 DNS 归属泄漏。

---

### 相关工具与完整资源
- **阅读本篇完整图文版**：[Windows / macOS 使用 Proxifier 给指定桌面软件单独挂载静态住宅代理教程](https://aabip.com/docs/proxifier-desktop-app-proxy.html)
- **免费纯本地格式转换器**：[代理格式一键批量转换](https://aabip.com/docs/proxy-formatter.html)（零上传，自动转义特殊字符）
- **全部 37 篇实战手册**：[安桥智联（AAB）技术文档中心](https://aabip.com/docs/)
- **透明 ISP 节点选配**：[全球原生静态住宅与动态代理](https://app.aabip.com/proxies.php)
