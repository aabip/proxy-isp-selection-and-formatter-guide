# Linux 终端、cURL、Git 与服务器环境变量配置 HTTP / SOCKS5 代理速查手册（速查版）

> **完整图文与详细配置步骤**：[https://aabip.com/docs/linux-curl-git-proxy-setup.html](https://aabip.com/docs/linux-curl-git-proxy-setup.html)
> 本文为 GitHub 速查版（Cheat Sheet），提炼了核心对照表、关键步骤与可直接运行的代码片段。

**核心摘要**：开发者命令行代理配置速查表：涵盖 Linux/macOS 临时环境变量、NO_PROXY 排除内网地址、cURL、Git、pip 与 Docker 代理配置及一键取消方法，复制即用。

---

## 一、单条命令测试（不影响全局环境，最推荐）

如果只是临时测一次接口或拉取一个文件，不要污染全局环境变量，直接在单条命令里传代理参数即可：

```text
# 1. cURL 走 HTTP 代理（-U 传账密无需手动转义密码符号）
curl -sS -x http://198.51.100.10:12321 -U "用户名:密码" https://ipinfo.io/json

# 2. cURL 走 SOCKS5 代理（--socks5-hostname 远程解析 DNS，防本地泄漏）
curl -sS --socks5-hostname 198.51.100.10:12322 -U "用户名:密码" https://ipinfo.io/json

# 3. 单次 pip 安装走代理（若密码含 @/# 请先用代理格式转换器转义）
pip install --proxy="http://用户名:密码@198.51.100.10:12321" requests
```

## 二、当前终端会话临时开启代理（含 `no_proxy` 防误伤）

如果接下来十几分钟内所有终端命令都需要走代理，复制下面这段（**请先用 [免费代理格式转换器](https://aabip.com/docs/proxy-formatter.html) 将含特殊字符的密码做好 URL 转义**）：

```text
# 开启（仅对当前终端窗口生效，关闭窗口自动失效）
PROXY_URL="http://用户名:转义后密码@198.51.100.10:12321"
export http_proxy="$PROXY_URL" https_proxy="$PROXY_URL" all_proxy="$PROXY_URL"
export HTTP_PROXY="$PROXY_URL" HTTPS_PROXY="$PROXY_URL" ALL_PROXY="$PROXY_URL"
export no_proxy="127.0.0.1,localhost,::1"
export NO_PROXY="127.0.0.1,localhost,::1"

# 验证是否生效
curl -sS https://ipinfo.io/json
```

```text
unset http_proxy https_proxy all_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY
```

## 三、Git 单独配置代理（仅加速 GitHub，不干扰其他程序）

`# 仅针对 github.com 启用代理（推荐，不影响国内 Gitee 等仓库） git config --global http.https://github.com.proxy "socks5h://用户名:转义后密码@198.51.100.10:12322" # 查看当前 Git 代理设置 git config --global --get http.https://github.com.proxy # 取消 Git 代理 git config --global --unset http.https://github.com.proxy` 💡服务器自动化进阶建议如果您在固定 IP 的海外云服务器上跑长期脚本，可以把服务器公网 IPv4 加入安桥智联控制台的 [IP 白名单](https://aabip.com/docs/auth-userpass-vs-whitelist.html)，这样脚本和环境变量里只需写 `http://198.51.100.10:12321`，既安全又省去在 `.bashrc` 或日志里明文暴露密码的风险。

```text
# 仅针对 github.com 启用代理（推荐，不影响国内 Gitee 等仓库）
git config --global http.https://github.com.proxy "socks5h://用户名:转义后密码@198.51.100.10:12322"

# 查看当前 Git 代理设置
git config --global --get http.https://github.com.proxy

# 取消 Git 代理
git config --global --unset http.https://github.com.proxy
```

## 常见问题速查

- **Q：为什么在 Linux 服务器上 `export http_proxy=...` 之后，连本机数据库或内部接口也报错了？**  
  A：这是因为忘记设置 `no_proxy`！设置全局环境变量时，务必加上 `export no_proxy="127.0.0.1,localhost,::1"`，确保本机回环流量和内网接口不经过外部代理。
- **Q：`http_proxy` 小写和 `HTTP_PROXY` 大写有什么区别？**  
  A：不同的 Linux 工具读取习惯不同（如 cURL 优先读小写 `http_proxy`，部分 Python/Go 程序读大写 `HTTP_PROXY`）。最稳妥的做法是在当前会话中把大小写都一起导出。
- **Q：临时测试完怎么彻底清除当前终端的代理环境变量？**  
  A：直接执行 `unset http_proxy https_proxy all_proxy HTTP_PROXY HTTPS_PROXY ALL_PROXY` 即可瞬间恢复直连，或者直接关闭当前终端窗口。

---

### 相关工具与完整资源
- **阅读本篇完整图文版**：[Linux 终端、cURL、Git 与服务器环境变量配置 HTTP / SOCKS5 代理速查手册](https://aabip.com/docs/linux-curl-git-proxy-setup.html)
- **免费纯本地格式转换器**：[代理格式一键批量转换](https://aabip.com/docs/proxy-formatter.html)（零上传，自动转义特殊字符）
- **全部 37 篇实战手册**：[安桥智联（AAB）技术文档中心](https://aabip.com/docs/)
- **透明 ISP 节点选配**：[全球原生静态住宅与动态代理](https://app.aabip.com/proxies.php)
