# 动态住宅代理实操指南：按次轮换、粘性会话（Sticky）与省流量技巧（速查版）

> **完整图文与详细配置步骤**：[https://aabip.com/docs/dynamic-residential-sticky-rotation.html](https://aabip.com/docs/dynamic-residential-sticky-rotation.html)
> 本文为 GitHub 速查版（Cheat Sheet），提炼了核心对照表、关键步骤与可直接运行的代码片段。

**核心摘要**：零基础掌握动态住宅代理（覆盖 190+ 国家与城市，¥39/3GB 起）的两种工作模式：每次请求自动换 IP 与粘性会话保持固定出口，附 Playwright 屏蔽图片省 80% 流量实战代码。

---

## 一、一张表选对工作模式

使用动态住宅代理时，您连接的是一个统一的**入口网关（Gateway）**，出口会自动从覆盖 **190+ 国家与城市** 的真实住宅池中调度 IP。您可以直接在安桥智联控制台按需生成以下两种模式的凭据：

| 模式类型 | 出口 IP 变化规律 | 典型适用场景 |
| :--- | :--- | :--- |
| **按次轮换（Rotating）** | 每次新连接自动切换一枚全新住宅 IP | 商品比价、Google/Amazon SERP 抓取、公开数据采集 |
| **粘性会话（Sticky Session）** | 在指定会话周期内尽量保持同一枚住宅 IP | 需要多步翻页、加购验证、多国落地页连续交互测试 |

## 二、快速上手 3 步骤

登录 [安桥智联控制台](https://app.aabip.com/clientarea.php) → 进入您的 **动态住宅代理** 订单详情页 → 选择目标国家（支持进一步精确到州/省、城市或 ASN）以及「轮换 / 粘性」模式，复制生成的网关主机、端口、用户名与密码。

```text
# 连续测试两次轮换网关（请替换为控制台生成的实际网关域名、端口与账密）
curl -sS -x http://网关地址:端口 -U "用户名:密码" https://ipinfo.io/json
curl -sS -x http://网关地址:端口 -U "用户名:密码" https://ipinfo.io/json
```

1. **在控制台选择地区与会话模式**
2. **用 `curl` 验证自动换 IP 效果**
3. **接入生产脚本并控制并发**

## 三、开发者省钱必学：Playwright 拦截非必要资源，立省 80% 流量

如果您用无头浏览器（Playwright / Puppeteer）走动态住宅抓取网页文字和价格，**默认加载图片、视频和广告脚本是最大的流量黑洞**。只需加 4 行路由拦截代码，每次页面加载就能从 3MB 降到 200KB：

```text
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(
        proxy={
            "server": "http://网关地址:端口",
            "username": "您的用户名",
            "password": "您的密码",
        }
    )
    page = context.new_page()

    # 拦截图片、视频、字体与样式表，只保留 HTML 与 JSON 数据，大幅节省按量计费流量
    page.route(
        "**/*",
        lambda route: route.abort()
        if route.request.resource_type in ("image", "media", "font", "stylesheet")
        else route.continue_(),
    )

    page.goto("https://example.com", wait_until="domcontentloaded", timeout=20000)
    print(page.title())
    browser.close()
```

## 常见问题速查

- **Q：什么是「轮换模式（Rotating）」和「粘性会话（Sticky Session）」？**  
  A：轮换模式是指您每发起一次新的 HTTP 请求，网关就自动分配一枚全新的住宅 IP，最适合单页抓取与高频比价；粘性会话是指在一段时间内（如 5–30 分钟）尽量帮您锁定同一枚住宅 IP，适合需要“登录 → 翻页 → 提交表单”等多步连贯操作的任务。
- **Q：动态住宅的流量有效期是多久？有什么使用规则？**  
  A：动态住宅与动态移动流量包自开通起有效期为 120 天（需在有效期内使用达 90%），建议按实际月度消耗量按需选购（3GB / 4GB / 51GB 阶梯套餐），用完随时续购或加购。
- **Q：为什么我用浏览器挂动态住宅刷网页，流量消耗得特别快？**  
  A：现代电商和社媒网页单次加载包含大量高清大图、视频流与第三方追踪脚本，随便刷几分钟就会吃掉几十 MB。如果用于数据采集，务必使用代码请求或按本文第 3 节拦截图片、字体和视频加载，可立省 70%–85% 流量费。

---

### 相关工具与完整资源
- **阅读本篇完整图文版**：[动态住宅代理实操指南：按次轮换、粘性会话（Sticky）与省流量技巧](https://aabip.com/docs/dynamic-residential-sticky-rotation.html)
- **免费纯本地格式转换器**：[代理格式一键批量转换](https://aabip.com/docs/proxy-formatter.html)（零上传，自动转义特殊字符）
- **全部 37 篇实战手册**：[安桥智联（AAB）技术文档中心](https://aabip.com/docs/)
- **透明 ISP 节点选配**：[全球原生静态住宅与动态代理](https://app.aabip.com/proxies.php)
