# Node.js（Axios / Playwright / Puppeteer）接入 HTTP 与 SOCKS5 代理实战（速查版）

> **完整图文与详细配置步骤**：[https://aabip.com/docs/nodejs-axios-puppeteer-proxy.html](https://aabip.com/docs/nodejs-axios-puppeteer-proxy.html)
> 本文为 GitHub 速查版（Cheat Sheet），提炼了核心对照表、关键步骤与可直接运行的代码片段。

**核心摘要**：面向前端与 Node.js 全栈开发者：提供经过验证的 Axios（含 https-proxy-agent 与 socks-proxy-agent）、Playwright 与 Puppeteer 带鉴权代理接入代码。

---

## 一、安装官方推荐代理扩展包

```text
npm install axios https-proxy-agent socks-proxy-agent
```

## 二、Axios 接入 HTTP 与 SOCKS5 代理（避坑稳定版）

```text
import axios from 'axios';
import { HttpsProxyAgent } from 'https-proxy-agent';
import { SocksProxyAgent } from 'socks-proxy-agent';

const HOST = '198.51.100.10';
const HTTP_PORT = '12321';
const SOCKS_PORT = '12322';
const USER = encodeURIComponent('your_username');
const PASS = encodeURIComponent('your_p@ss#word');

// 1. 通过 HTTP 代理访问 HTTPS 目标站（最推荐）
async function testHttpProxy() {
  const agent = new HttpsProxyAgent(`http://${USER}:${PASS}@${HOST}:${HTTP_PORT}`);
  const { data } = await axios.get('https://ipinfo.io/json', {
    httpsAgent: agent,
    proxy: false, // 关键：禁用 Axios 自带 proxy 解析，防止与 agent 冲突
    timeout: 15000,
  });
  console.log('[HTTP 代理成功]', data.ip, data.country, data.org);
}

// 2. 通过 SOCKS5h（远程 DNS）代理访问
async function testSocks5Proxy() {
  const agent = new SocksProxyAgent(`socks5h://${USER}:${PASS}@${HOST}:${SOCKS_PORT}`);
  const { data } = await axios.get('https://ipinfo.io/json', {
    httpAgent: agent,
    httpsAgent: agent,
    proxy: false,
    timeout: 15000,
  });
  console.log('[SOCKS5 代理成功]', data.ip, data.country, data.org);
}

testHttpProxy().catch(console.error);
```

## 三、Puppeteer 接入带鉴权代理

`import puppeteer from 'puppeteer'; async function run() { const browser = await puppeteer.launch({ headless: 'new', args: [ '--proxy-server=http://198.51.100.10:12321', // 仅填协议、IP 与端口 '--no-sandbox', ], }); const page = await browser.newPage(); // 在打开目标页面之前注入代理账号与密码 await page.authenticate({ username: 'your_username', password: 'your_p@ss#word', }); await page.goto('https://ipinfo.io/json', { waitUntil: 'networkidle2', timeout: 20000 }); console.log(await page.evaluate(() => document.body.innerText)); await browser.close(); } run().catch(console.error);` 💡提示：使用 Node.js Playwright 更简单如果您的项目可以选型，推荐优先用 Playwright（`npm install playwright`），它原生支持在 `browser.newContext({ proxy: { server, username, password } })` 中为每个上下文分配不同代理，无需频繁重启整个浏览器进程，内存占用大幅降低。

```text
import puppeteer from 'puppeteer';

async function run() {
  const browser = await puppeteer.launch({
    headless: 'new',
    args: [
      '--proxy-server=http://198.51.100.10:12321', // 仅填协议、IP 与端口
      '--no-sandbox',
    ],
  });

  const page = await browser.newPage();
  // 在打开目标页面之前注入代理账号与密码
  await page.authenticate({
    username: 'your_username',
    password: 'your_p@ss#word',
  });

  await page.goto('https://ipinfo.io/json', { waitUntil: 'networkidle2', timeout: 20000 });
  console.log(await page.evaluate(() => document.body.innerText));
  await browser.close();
}

run().catch(console.error);
```

## 常见问题速查

- **Q：为什么在 Axios 里直接写 `proxy: { host, port, auth }` 访问 HTTPS 网站经常报错？**  
  A：Axios 内置的 `proxy` 选项在处理 HTTPS 隧道（HTTP CONNECT）时存在历史兼容缺陷。生产环境强烈建议配合 `https-proxy-agent`（HTTP 代理）或 `socks-proxy-agent`（SOCKS5 代理）并将 `proxy: false` 传入 Axios，100% 稳定。
- **Q：Puppeteer 怎么给带密码的代理鉴权？**  
  A：在 `puppeteer.launch()` 的 `args` 里只传 `--proxy-server=http://host:port`（不要把账密塞进命令行参数），然后在新建 `page` 后调用 `await page.authenticate({ username, password })` 完成认证。

---

### 相关工具与完整资源
- **阅读本篇完整图文版**：[Node.js（Axios / Playwright / Puppeteer）接入 HTTP 与 SOCKS5 代理实战](https://aabip.com/docs/nodejs-axios-puppeteer-proxy.html)
- **免费纯本地格式转换器**：[代理格式一键批量转换](https://aabip.com/docs/proxy-formatter.html)（零上传，自动转义特殊字符）
- **全部 37 篇实战手册**：[安桥智联（AAB）技术文档中心](https://aabip.com/docs/)
- **透明 ISP 节点选配**：[全球原生静态住宅与动态代理](https://app.aabip.com/proxies.php)
