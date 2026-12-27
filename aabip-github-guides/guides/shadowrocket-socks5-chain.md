# iOS / iPadOS 使用 Shadowrocket 配置静态住宅 SOCKS5 与链式路由教程（速查版）

> **完整图文与详细配置步骤**：[https://aabip.com/docs/shadowrocket-socks5-chain.html](https://aabip.com/docs/shadowrocket-socks5-chain.html)
> 本文为 GitHub 速查版（Cheat Sheet），提炼了核心对照表、关键步骤与可直接运行的代码片段。

**核心摘要**：详尽演示在 iPhone / iPad 上用 Shadowrocket 接入静态住宅 SOCKS5 节点、开启 UDP 转发、配置“代理通过（Proxy Via）”双跳链式加速以及防泄漏设置。

---

## 一、4 步在 Shadowrocket 添加静态住宅 SOCKS5

在 iPhone / iPad 上打开 Shadowrocket，点击首页右上角的 **`+`** 号。

1. **打开添加节点界面**
2. **选择类型并填写 4 项凭证**
3. **按需开启 UDP 转发**
4. **切换全局路由并连通测试**

## 二、进阶必学：配置「代理通过（链式路由）」实现低延迟 + 原生落地

如果您直连海外静态住宅感觉图片/视频加载偏慢，Shadowrocket 原生内置了非常简洁的链式代理功能，无需手写任何代码：

1. **准备入口节点**
2. **给静态住宅节点绑定前置中转**
3. **设置「代理通过（Proxy Via）」**
4. **选中静态住宅节点连接并验收**

## 常见问题速查

- **Q：为什么在 Shadowrocket 里配置完静态住宅，点连通性测试显示超时，但挂上代理链就秒通了？**  
  A：这是最常见的跨境网络现象。纯海外静态住宅 ISP 的网络面向当地居民优化，国内移动/电信/联通直连有时丢包严重或延迟高。通过「代理通过（Proxy Via）」挂一个低延迟合规中转入口后，就能实现“既有高速通道，又保留原生静态住宅出口”。
- **Q：Shadowrocket 里全局路由该选「配置」还是「代理」？**  
  A：如果这台 iPhone 是专门用来做 TikTok / 海外社媒的专用机，建议全局路由直接选 **「代理（Proxy）」**，防止任何系统服务或分流规则漏走直连暴露本地 IP。
- **Q：怎么防止 iPhone 锁屏断连导致后台 App 漏出真实 IP？**  
  A：进入 Shadowrocket 底部的「设置 → 按需连接（On Demand）」，开启按需连接开关，这样手机亮屏或切换 Wi-Fi 时会自动维持代理隧道不断开。

---

### 相关工具与完整资源
- **阅读本篇完整图文版**：[iOS / iPadOS 使用 Shadowrocket 配置静态住宅 SOCKS5 与链式路由教程](https://aabip.com/docs/shadowrocket-socks5-chain.html)
- **免费纯本地格式转换器**：[代理格式一键批量转换](https://aabip.com/docs/proxy-formatter.html)（零上传，自动转义特殊字符）
- **全部 37 篇实战手册**：[安桥智联（AAB）技术文档中心](https://aabip.com/docs/)
- **透明 ISP 节点选配**：[全球原生静态住宅与动态代理](https://app.aabip.com/proxies.php)
