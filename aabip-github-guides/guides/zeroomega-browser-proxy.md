# Chrome / Edge 浏览器插件 ZeroOmega 配置 HTTP/SOCKS5 代理完整教程（速查版）

> **完整图文与详细配置步骤**：[https://aabip.com/docs/zeroomega-browser-proxy.html](https://aabip.com/docs/zeroomega-browser-proxy.html)
> 本文为 GitHub 速查版（Cheat Sheet），提炼了核心对照表、关键步骤与可直接运行的代码片段。

**核心摘要**：手把手教你在 Chrome 或 Edge 浏览器中用 ZeroOmega（SwitchyOmega 现代继承版）快速挂载静态住宅代理，并重点避开 Chromium 不支持 SOCKS5 密码认证的经典大坑。

---

## 一、先记一个核心避坑点

如果您在安桥智联控制台看到同时提供了 HTTP 端口和 SOCKS5 端口，在 **ZeroOmega** 中请务必选择 **`HTTP`** 协议并填写 **HTTP 端口**。不要在浏览器插件里直连带密码的 SOCKS5，否则浏览器不会发送密码导致 100% 无法上网。

## 二、5 步完成 ZeroOmega 配置

打开 Chrome 网上应用店或 Microsoft Edge 加载项商店，搜索 **`Proxy SwitchyOmega 3 (ZeroOmega)`** 并点击安装。安装后建议点击浏览器右上角拼图图标，将 ZeroOmega 固定到工具栏。

1. **安装 ZeroOmega 扩展**
2. **新建代理情景模式**
3. **填入代理地址与账密**
4. **应用选项（千万别漏点！）**
5. **切换情景模式并验收**

## 三、进阶技巧：给不同项目建独立 Chrome 用户

如果您想把工作账号和日常中文网页彻底分开，可以在 Chrome 右上角点击头像 → **「添加」** 一个全新的浏览器配置文件（比如命名“海外业务”），只在那个新窗口里安装 ZeroOmega 并挂载静态住宅代理，既不干扰日常刷国内网站，Cookie 也能独立隔离。

## 常见问题速查

- **Q：为什么推荐 ZeroOmega 而不是老版 Proxy SwitchyOmega？**  
  A：老版 SwitchyOmega 基于 Chrome Manifest V2 开发，已停止维护并在新版 Chrome 中被陆续停用；ZeroOmega 是开源社区基于 Manifest V3 维护的现代兼容版本，界面与配置逻辑几乎一致，可在 Chrome 与 Edge 应用商店正常安装。
- **Q：为什么我用 ZeroOmega 选 SOCKS5 填了账号密码，打开网页一直报错？**  
  A：这是 Chrome/Edge 浏览器内核本身的底层限制——Chromium 不支持为 SOCKS5 协议提交用户名和密码。解决方式极其简单：把 ZeroOmega 的协议下拉框改为 **HTTP**，端口号换成控制台里的 **HTTP 端口**，立刻就能丝滑连通。
- **Q：用 ZeroOmega 能替代指纹浏览器做亚马逊多店铺防关联吗？**  
  A：不能完全替代。ZeroOmega 只改变浏览器的出口 IP，不会隔离硬件指纹、时区和 WebRTC。如果您做高风控多店铺运营，请务必使用 [AdsPower](https://aabip.com/docs/adspower-static-isp-setup.html) 或 [比特浏览器](https://aabip.com/docs/bitbrowser-proxy-setup.html)。

---

### 相关工具与完整资源
- **阅读本篇完整图文版**：[Chrome / Edge 浏览器插件 ZeroOmega 配置 HTTP/SOCKS5 代理完整教程](https://aabip.com/docs/zeroomega-browser-proxy.html)
- **免费纯本地格式转换器**：[代理格式一键批量转换](https://aabip.com/docs/proxy-formatter.html)（零上传，自动转义特殊字符）
- **全部 37 篇实战手册**：[安桥智联（AAB）技术文档中心](https://aabip.com/docs/)
- **透明 ISP 节点选配**：[全球原生静态住宅与动态代理](https://app.aabip.com/proxies.php)
