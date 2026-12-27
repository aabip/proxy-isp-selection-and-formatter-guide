# Clash Verge Rev（dialer-proxy 链式模板）与 Android v2rayNG / NekoBox 配置指南（速查版）

> **完整图文与详细配置步骤**：[https://aabip.com/docs/clash-android-socks5-guide.html](https://aabip.com/docs/clash-android-socks5-guide.html)
> 本文为 GitHub 速查版（Cheat Sheet），提炼了核心对照表、关键步骤与可直接运行的代码片段。

**核心摘要**：提供可直接套用的 Clash Verge Rev / Mihomo 标准 SOCKS5 与 dialer-proxy 链式 YAML 配置模板，以及安卓手机端 v2rayNG / NekoBox 添加静态住宅代理的详细图文步骤。

---

## 一、Clash Verge Rev / Mihomo 标准 YAML 模板

在 Clash Verge Rev 中，您可以将静态住宅 ISP 写入配置文件的 `proxies:` 区块。若需要前置中转加速，只需加上一行 **`dialer-proxy`** 指向您的前置中转节点名（无需前置中转时删掉 `dialer-proxy` 那一行即可）：

```text
proxies:
  # 1. 静态住宅 ISP 落地节点（请替换 server / port / username / password）
  - name: "AAB-US-ISP-01"
    type: socks5
    server: "198.51.100.10"
    port: 12322
    username: "your_username"
    password: "your_password"
    udp: true
    # 可选：填写您配置文件中已有的中转节点或策略组名称，实现链式加速
    # 直连时请注释或删除下面这一行
    dialer-proxy: "您的中转入口节点名"

proxy-groups:
  - name: "业务静态出口"
    type: select
    proxies:
      - "AAB-US-ISP-01"

rules:
  # 专用运营机建议全部流量走静态住宅出口，避免漏流
  - MATCH,业务静态出口
```

- 保存配置并确保没有语法报错弹窗，在左侧「代理」页面选中 **`AAB-US-ISP-01`**。
- 在「设置」中开启 **系统代理**（若需接管所有桌面软件与 UDP，以管理员权限开启 **TUN 模式**）。
- 浏览器打开 `https://ipinfo.io/json`，确认返回的 IP 为您的静态住宅 IP 而非中转入口 IP。

## 二、Android 安卓手机端：v2rayNG 配置步骤

打开安卓端 **v2rayNG**，点击右上角 **`+`** 号 → 选择 **「手动输入 [Socks]」**。

1. **新建标准 Socks 节点**
2. **填写 5 项代理参数**
3. **开启全局模式并连接**
4. **验收出口 IP**

## 三、Android 端进阶：NekoBox 配置链式路由

如果安卓端直连海外静态住宅延迟高，可在 **NekoBox** 中轻松组合链式代理：

- 按同样方式先添加好「中转入口节点」与「静态住宅 SOCKS5 节点」。
- 点击右上角 `+` → 选择 **「手动输入 → 链式代理」**。
- 在链式列表里按顺序加入：第 1 项选中转入口，第 2 项选静态住宅 SOCKS5 落地节点，保存后启动连接即可。

## 常见问题速查

- **Q：为什么老版 Clash Meta 或原版 Clash 写 `dialer-proxy` 会报错？**  
  A：`dialer-proxy` 是 Mihomo（原 Clash.Meta）内核原生支持的现代链式路由字段。请确保您使用的是新版 Clash Verge Rev 并已切换至 Mihomo 内核，且 `dialer-proxy` 的值必须与您的中转节点/策略组名称完全一致（区分大小写和空格）。
- **Q：安卓手机做海外社媒运营，推荐 v2rayNG 还是 NekoBox？**  
  A：两者均完美支持标准 SOCKS5 静态住宅。如果只需要直连单个静态住宅，v2rayNG 轻量直观；如果需要「中转 + 静态住宅落地」的链式代理，NekoBox（或 Sing-box 客户端）对多跳链式配置更顺手。

---

### 相关工具与完整资源
- **阅读本篇完整图文版**：[Clash Verge Rev（dialer-proxy 链式模板）与 Android v2rayNG / NekoBox 配置指南](https://aabip.com/docs/clash-android-socks5-guide.html)
- **免费纯本地格式转换器**：[代理格式一键批量转换](https://aabip.com/docs/proxy-formatter.html)（零上传，自动转义特殊字符）
- **全部 37 篇实战手册**：[安桥智联（AAB）技术文档中心](https://aabip.com/docs/)
- **透明 ISP 节点选配**：[全球原生静态住宅与动态代理](https://app.aabip.com/proxies.php)
