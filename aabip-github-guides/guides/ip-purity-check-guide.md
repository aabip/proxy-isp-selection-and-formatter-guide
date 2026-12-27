# 5 大 IP 纯净度检测工具实操教程：ASN、风险值与 WebRTC/DNS 防泄漏自检（速查版）

> **完整图文与详细配置步骤**：[https://aabip.com/docs/ip-purity-check-guide.html](https://aabip.com/docs/ip-purity-check-guide.html)
> 本文为 GitHub 速查版（Cheat Sheet），提炼了核心对照表、关键步骤与可直接运行的代码片段。

**核心摘要**：汇总跨境卖家与开发者常用的 5 个权威 IP 检测站点（IPinfo、Ping0、Scamalytics、BrowserLeaks、Whoer），教你看懂 ASN 类型、风险值与防泄漏关键指标，不花冤枉钱。

---

## 一、5 大权威检测工具速查表（建议收藏）

配置好代理后，在您的目标浏览器窗口里依次打开以下站点，3 分钟就能把整套网络环境摸得一清二楚：

| 工具网址 | 核心查什么 | 合格参考标准 |
| :--- | :--- | :--- |
| **`https://ipinfo.io/json`** | **真实出口 IP、城市、ASN 运营商** | 国家与购买一致，`org` 显示本土持牌宽带运营商（而非云服务器商） |
| **`https://ping0.cc`** | **原生/广播标识、双 ISP、综合风控值** | 绿色低风险区间、家庭宽带/双 ISP 标识优先 |
| **`https://scamalytics.com/ip`** | **反欺诈风险评分（0–100）** | 建议优先关注中低风险区间（结合多库交叉判断，勿只看单一站点） |
| **`https://browserleaks.com/webrtc`** | **WebRTC 本地真实 IP 泄漏** | `Public IP Address` 只显示海外代理 IP，不出现本地宽带 IP |
| **`https://whoer.net`** | **综合伪装度（时区 / 语言 / DNS）** | 重点排查页面底部有无红色「Time Zone」或「DNS」地区冲突警告 |

## 二、4 步完整环境自检 SOP

打开 `https://ipinfo.io/json`（或在终端用 `curl` 访问）。先确认返回的 `ip` 就是您在安桥智联控制台拿到的 IP，再看 `org` 字段，例如 `AS7018 AT&T Services, Inc.` 或 `AS7922 Comcast Cable` 即属于典型的原生本土宽带 ISP。

1. **第一步：核对出口归属与 ASN（IPinfo）**
2. **第二步：排查 WebRTC 与 DNS 泄漏（最关键！）**
3. **第三步：核对时区与语言一致性（Whoer）**
4. **第四步：交叉参考风险库（Ping0 / Scamalytics）**

## 常见问题速查

- **Q：5 个网站都需要全部 0 分满分才能做跨境业务吗？**  
  A：不需要，也不存在全球所有第三方库同时永远 0 分的 IP。真正决定平台风控的是：① 核心 ASN 归属是否为原生住宅 ISP；② 浏览器时区、语言、DNS、WebRTC 是否零泄漏；③ 是否为一人独享不与他人共享。个别非官方小数据库的滞后评分无需过度焦虑。
- **Q：BrowserLeaks 里查出 WebRTC 泄露了中国本地 IP 怎么修？**  
  A：如果使用指纹浏览器（AdsPower / 比特浏览器），进入环境设置把 WebRTC 改为「替换」或「禁用」即可；如果使用普通 Chrome，请安装 WebRTC Control 类隐私扩展或改用指纹浏览器。
- **Q：为什么 Whoer 提示 DNS 地区和 IP 不一致？**  
  A：说明您的浏览器或客户端正在用本地电脑的宽带 DNS 解析域名（常见于使用了普通 `socks5://` 而不是 `socks5h://`，或系统未接管 UDP 53 端口）。请开启远程 DNS 解析、切换 HTTP 协议，或在指纹浏览器里使用内置防 DNS 泄漏选项。

---

### 相关工具与完整资源
- **阅读本篇完整图文版**：[5 大 IP 纯净度检测工具实操教程：ASN、风险值与 WebRTC/DNS 防泄漏自检](https://aabip.com/docs/ip-purity-check-guide.html)
- **免费纯本地格式转换器**：[代理格式一键批量转换](https://aabip.com/docs/proxy-formatter.html)（零上传，自动转义特殊字符）
- **全部 37 篇实战手册**：[安桥智联（AAB）技术文档中心](https://aabip.com/docs/)
- **透明 ISP 节点选配**：[全球原生静态住宅与动态代理](https://app.aabip.com/proxies.php)
