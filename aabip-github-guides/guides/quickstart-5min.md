# 5 分钟新手入门：从选购开通到完成首次代理连通验证（速查版）

> **完整图文与详细配置步骤**：[https://aabip.com/docs/quickstart-5min.html](https://aabip.com/docs/quickstart-5min.html)
> 本文为 GitHub 速查版（Cheat Sheet），提炼了核心对照表、关键步骤与可直接运行的代码片段。

**核心摘要**：手把手带零基础新手在 5 分钟内完成安桥智联注册、选购指定国家/城市 ISP、自动发货获取凭证，并用一条命令或浏览器验证代理已生效。

---

## 二、4 步完成首次开通与验证

访问 [安桥智联控制台注册页](https://app.aabip.com/register.php)，输入常用电子邮箱，完成人机验证后获取 6 位邮箱验证码，设置 8 位以上登录密码即可自动登录。

1. **注册并登录控制台**
2. **选择代理类型与目标地区**
3. **在「我的代理」提取连接凭证**
4. **30 秒验证代理是否已畅通**

## 三、终端一条命令验证连通性（Windows / macOS 通用）

`# HTTP 协议验证（请将 IP、端口、用户名、密码 替换为控制台实际值） curl -sS -x http://198.51.100.10:12321 -U "您的用户名:您的密码" https://ipinfo.io/json # SOCKS5 协议验证（远程解析 DNS） curl -sS --socks5-hostname 198.51.100.10:12322 -U "您的用户名:您的密码" https://ipinfo.io/json` 如果终端返回类似下面的 JSON 结果，说明代理已经 100% 畅通，可以直接投入业务使用：

```text
# HTTP 协议验证（请将 IP、端口、用户名、密码 替换为控制台实际值）
curl -sS -x http://198.51.100.10:12321 -U "您的用户名:您的密码" https://ipinfo.io/json

# SOCKS5 协议验证（远程解析 DNS）
curl -sS --socks5-hostname 198.51.100.10:12322 -U "您的用户名:您的密码" https://ipinfo.io/json
```

```text
{
  "ip": "198.51.100.10",
  "city": "Los Angeles",
  "region": "California",
  "country": "US",
  "org": "AS7018 AT&T Services, Inc."
}
```

## 四、下一步做什么？

连通验证通过后，根据您的具体使用工具，点击对应实战手册继续操作：

- 跨境店铺 / 社媒防关联 → [AdsPower 配置静态住宅 ISP 完整教程](https://aabip.com/docs/adspower-static-isp-setup.html) 或 [比特浏览器配置教程](https://aabip.com/docs/bitbrowser-proxy...
- 日常网页测试 → [Chrome / Edge 插件 ZeroOmega 配置教程](https://aabip.com/docs/zeroomega-browser-proxy.html)
- 自动化与数据采集 → [Python Requests & Playwright 接入教程](https://aabip.com/docs/python-requests-playwright-proxy.html)
- 深度环境自检 → [5 大 IP 纯净度检测与防泄漏自检](https://aabip.com/docs/ip-purity-check-guide.html)

## 常见问题速查

- **Q：付款后多久能拿到代理 IP 和账号密码？**  
  A：付款成功后系统会自动触发全自动开通流程，通常 10–30 秒内就会在控制台「我的代理」中显示完整的 IP、端口、用户名与密码，无需等待人工发货。
- **Q：为什么我刚开通的代理复制进软件后显示连接失败？**  
  A：90% 的情况是因为把 HTTP 端口填到了 SOCKS5 协议下（或反之），或者复制时前后多带了空格。请先在控制台核对协议与对应端口，或使用本文第 4 步的 curl 命令 3 秒定位。
- **Q：我买的静态住宅下个月想继续保留同一个 IP 怎么办？**  
  A：只要在到期前完成续费（或保持账户余额充足并开启「自动续费」），原 IP 就会无缝顺延。请勿等过期被系统回收后再买，回收后原 IP 无法找回。

---

### 相关工具与完整资源
- **阅读本篇完整图文版**：[5 分钟新手入门：从选购开通到完成首次代理连通验证](https://aabip.com/docs/quickstart-5min.html)
- **免费纯本地格式转换器**：[代理格式一键批量转换](https://aabip.com/docs/proxy-formatter.html)（零上传，自动转义特殊字符）
- **全部 37 篇实战手册**：[安桥智联（AAB）技术文档中心](https://aabip.com/docs/)
- **透明 ISP 节点选配**：[全球原生静态住宅与动态代理](https://app.aabip.com/proxies.php)
