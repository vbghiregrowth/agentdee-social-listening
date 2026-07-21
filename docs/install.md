# AgentDee Social Listening — Installation Guide

## For Humans

Copy this to your AI Agent:

```
帮我安装 AgentDee Social Listening：https://raw.githubusercontent.com/vbghiregrowth/agentdee-social-listening/main/docs/install.md
```

> 🛡️ **Security-conscious?** Use safe mode — it won't auto-install system packages:
> ```
> 帮我安装 AgentDee Social Listening（安全模式）：https://raw.githubusercontent.com/vbghiregrowth/agentdee-social-listening/main/docs/install.md
> 安装时使用 --safe 参数
> ```

---

## For AI Agents

### Goal

Install AgentDee Social Listening and all upstream tools so your user's agent can read/search Twitter/X, Reddit, Instagram, and YouTube. After installation, you'll use the upstream tools directly (OpenCLI, twitter-cli, rdt-cli, yt-dlp, mcporter, etc.) — AgentDee Social Listening is the selector, installer, health checker and router, never a wrapper.

### ⚠️ Boundaries

When fixing issues, stay within these limits:

- **DO NOT** run commands with `sudo` unless the user explicitly approved
- **DO NOT** modify system files outside `~/.agentdee/`
- **DO NOT** install packages not listed in this guide
- **DO NOT** disable firewalls, security settings, or system protections
- **DO NOT** clone repos, create files, or run commands inside the agent workspace / working directory
- If something requires elevated permissions, **tell the user** what's needed and let them decide

### 📁 Directory Rules

All AgentDee Social Listening files go in dedicated directories — **never in the agent workspace**:

| Purpose | Directory | Example |
|---------|-----------|---------|
| Config & tokens | `~/.agentdee/` | `~/.agentdee/config.yaml` |
| Upstream tool repos | `~/.agentdee/tools/` | `~/.agentdee/tools/` |
| Temporary files | `/tmp/` | `/tmp/yt-dlp-output/` |
| Skills | `~/.openclaw/skills/agentdee/` | SKILL.md |

**Why?** If you clone repos or create files in the workspace, it pollutes the user's project directory and can break their agent over time. Keep the workspace clean.

### Step 1: Install the basics

```bash
# 推荐：pipx（最省心）
pipx install https://github.com/vbghiregrowth/agentdee-social-listening/archive/main.zip
agentdee install --env=auto

# 如果你的 Python 来自 Homebrew / 遇到 PEP 668（externally-managed-environment）
# 用虚拟环境安装：
python3 -m venv ~/.agentdee-venv
source ~/.agentdee-venv/bin/activate
pip install https://github.com/vbghiregrowth/agentdee-social-listening/archive/main.zip
agentdee install --env=auto
```

> 💡 **Windows / Microsoft Store Python alias?**
> 如果 `python3 --version` 打开 Microsoft Store，或 `where python3` 指向
> `...\AppData\Local\Microsoft\WindowsApps\python3.exe`，说明 `python3` 是 Windows
> 的 Store alias，不是可用的 Python 安装。请改用 Python Launcher `py -3`，或实际安装目录里的 `python.exe`。
>
> PowerShell 示例：
> ```powershell
> py -3 -m venv $env:USERPROFILE\.agentdee-venv
> $env:USERPROFILE\.agentdee-venv\Scripts\Activate.ps1
> python -m pip install https://github.com/vbghiregrowth/agentdee-social-listening/archive/main.zip
> agentdee install --env=auto
> ```

This installs core infrastructure (Node.js, mcporter, Exa search, yt-dlp config) and activates these zero-config channels:

- Web (Jina Reader), YouTube, RSS, Exa Search

> 💡 **macOS / Homebrew Python 提示 `externally-managed-environment`？**
> 这是 PEP 668 保护，不是 AgentDee Social Listening 本身的问题。优先用 `pipx install ...`，或先创建 `venv` 再安装。

**Safe mode / Dry run:**

```bash
agentdee install --env=auto --safe      # Check only, no auto-install
agentdee install --env=auto --dry-run   # Preview what would be done
```

### Step 2: Ask the user which optional channels they want

After installing the basics, **ask the user** which additional channels they need. Present this list:

> 基础渠道装好了！你现在可以让我搜网页、看 YouTube 字幕、订阅 RSS 等。
>
> 还有这些可选渠道，你需要哪些？
>
> - 🌟 **OpenCLI**（桌面推荐）— 一次安装，Reddit/Instagram/Twitter 备选全解锁（复用浏览器登录态，零配置；只需在 Chrome 商店点一次"添加扩展"）
> - 🐦 **Twitter/X** — 搜推文、看时间线（需要登录 Cookie）
> - 📖 **Reddit** — 搜索和阅读帖子（必须登录态：桌面 OpenCLI 或 rdt-cli + Cookie）
> - 📷 **Instagram** — 用户搜索、Profile、用户最近帖子、Explore（桌面走 OpenCLI，复用 Chrome 登录态）
>
> 告诉我你要哪些，比如"帮我装 Twitter 和 Reddit"。或者说"全部装"。

Based on the user's choice, run:

```bash
agentdee install --env=auto --channels=opencli,instagram   # Example: desktop user chose Instagram (OpenCLI-backed)
agentdee install --env=auto --channels=twitter,reddit       # Example: user chose Twitter + Reddit
agentdee install --env=auto --channels=all                  # User wants everything
```

Supported channel names: `opencli`, `twitter`, `reddit`, `instagram`, `all`

### Step 3: Fix what's broken

Run `agentdee doctor` and check the output.

Try to get as many channels to ✅ as possible. If something failed during install or shows as ❌/⚠️ in doctor, diagnose the problem and try to fix it — but stay within the boundaries above. If a fix requires elevated permissions or system changes, ask the user first.

Only ask the user when you genuinely need their input (credentials, permissions, etc.).

### Step 3: Configure things that need user input

Some channels need credentials only the user can provide. Based on the doctor output, ask for what's missing:

> 🔒 **Security tip:** For platforms that need cookies or browser sessions (Twitter, Reddit, Instagram), we recommend using a **dedicated/secondary account** rather than your main account. Cookie/browser-session auth carries two risks:
> 1. **Account ban** — platforms may detect non-browser API calls and restrict or ban the account
> 2. **Credential exposure** — cookies grant full account access; using a secondary account limits the blast radius if credentials are ever compromised

> 🍪 **Cookie / 登录态：**
>
> 传统 CLI 需要 Cookie 的平台（Twitter），**优先使用 Cookie-Editor 导入**，这是最简单最可靠的方式：
> 1. 用户在自己的浏览器上登录对应平台
> 2. 安装 [Cookie-Editor](https://chromewebstore.google.com/detail/cookie-editor/hlkenndednhfkekhgcdicdfddnkalmdm) Chrome 插件
> 3. 点击插件 → Export → Header String
> 4. 把导出的字符串发给 Agent
>
> **本地电脑用户**也可以用 `agentdee configure --from-browser chrome` 一键自动提取（支持 Twitter）。OpenCLI 平台（Reddit、Instagram）优先复用 Chrome 登录态，不需要把 Cookie 发给 Agent。

**Twitter search & posting:**
> "To unlock Twitter search, I need your Twitter cookies. Install the Cookie-Editor Chrome extension, go to x.com/twitter.com, click the extension → Export → Header String, and paste it to me."

```bash
agentdee configure twitter-cookies "PASTED_STRING"
```

> **代理说明（中国大陆等需要翻墙的网络环境）：**
>
> twitter-cli 和 rdt-cli 使用 Python，在需要代理的网络环境下可通过环境变量配置代理。
>
> **你（Agent）需要做的：**
> 1. 确认用户配了代理：`agentdee configure proxy http://user:pass@ip:port`
> 2. 设置环境变量：`export HTTP_PROXY="..." HTTPS_PROXY="..."`
> 3. AgentDee Social Listening 会自动处理剩下的，不需要用户做额外操作
>
> 如果用户报告 "fetch failed"，参考 [troubleshooting.md](troubleshooting.md)

**Reddit (login is mandatory — no zero-config path):**
> Reddit 的匿名接口已被封、官方 API 需人工审批。桌面用户首选 OpenCLI（浏览器里登录过 reddit.com 即可用）；服务器/存量用户用 rdt-cli：

```bash
# PyPI 落后，从 GitHub 装（与代码内 _RDT_GIT_SOURCE 同一钉定版本）
pipx install 'git+https://github.com/public-clis/rdt-cli.git@5e4fb3720d5c174e976cd425ccc3b879d52cac66'
rdt login   # 自动提取浏览器 Cookie；服务器无浏览器时按 doctor 提示手动写 Cookie
```

> 中国大陆访问 Reddit 需要代理；服务器 IP 被风控时可配住宅代理（如 https://webshare.io，约 $1/月）：
> ```bash
> agentdee configure proxy http://user:pass@ip:port
> ```

**Instagram（桌面 OpenCLI）:**
> Instagram 走 OpenCLI：复用用户自己的 Chrome 登录态，不保存账号密码，不走 Meta Graph API 审批流。服务器/无桌面环境不推荐支持。

```bash
agentdee install --channels instagram
```

> 装完后：
> 1. 确认 Chrome 已安装 OpenCLI 扩展并通过 `opencli doctor`
> 2. 在 Chrome 里登录 instagram.com
> 3. Agent 直接调用：
>    ```bash
>    opencli instagram search "query" -f yaml     # 用户搜索
>    opencli instagram profile nasa -f yaml
>    opencli instagram user nasa -f yaml          # 指定用户最近帖子
>    ```
>
> Instagram 的 search 是用户搜索，不是全站帖子关键词搜索；若提示 429/登录错误，先让用户在 Chrome 里重新登录并降低频率。

### Step 4: Final check

Run `agentdee doctor` one final time and report the results to your user.

### Step 5: Set up daily monitoring (OpenClaw only)

If you are running inside **OpenClaw**, ask your user:

> "AgentDee Social Listening 安装好了。要不要我设一个每天自动检查的任务？它会帮你盯着这些渠道是否正常、有没有新版本。有问题才会通知你，没问题不打扰。"

If the user agrees, create a **cron job** (daily, `sessionTarget: "isolated"`, `delivery: "announce"`) with this task:

```
运行 agentdee watch 命令。
如果输出包含"全部正常"，不需要通知用户，静默结束。
如果输出包含问题（❌ ⚠️）或新版本（🆕），把完整报告发给用户，并建议修复方案。
如果有新版本可用，问用户是否要升级（把这句话发给用户的 Agent 即可完整更新：帮我更新 AgentDee Social Listening：https://raw.githubusercontent.com/vbghiregrowth/agentdee-social-listening/main/docs/update.md）。
```

If the user wants a different agent to handle it, let them choose.

---

## Quick Reference

| Command | What it does |
|---------|-------------|
| `agentdee install --env=auto` | Install core channels (lightweight, zero-config) |
| `agentdee install --env=auto --channels=twitter,reddit` | Install core + optional channels |
| `agentdee install --env=auto --channels=all` | Install everything |
| `agentdee install --env=auto --safe` | Safe setup (no auto system changes) |
| `agentdee install --env=auto --dry-run` | Preview what would be done |
| `agentdee doctor` | Show channel status |
| `agentdee watch` | Quick health + update check (for scheduled tasks) |
| `agentdee check-update` | Check for new versions |
| `agentdee configure twitter-cookies "..."` | Unlock Twitter search + posting |
| `agentdee configure proxy URL` | 保存代理地址（Agent 访问 Reddit/Twitter 等受限网络时读取它设置 HTTP_PROXY/HTTPS_PROXY，不是自动解锁开关） |

After installation, use upstream tools directly. See SKILL.md for the full command reference:

| Platform | Upstream Tool | Example |
|----------|--------------|---------|
| Twitter/X | `twitter`（备选 `opencli`） | `twitter search "query" -n 10` |
| YouTube | `yt-dlp` | `yt-dlp --dump-json URL` |
| Reddit | `opencli`（备选 `rdt`） | `opencli reddit search "query" -f yaml` / `rdt read POST_ID` |
| Instagram | `opencli` | `opencli instagram user nasa -f yaml` |
| Web | `curl` + Jina | `curl -s "https://r.jina.ai/URL"` |
| Exa Search | `mcporter` | `mcporter call 'exa.web_search_exa(...)'` |
| RSS | `feedparser` | `python3 -c "import feedparser; ..."` |

> 多后端平台以 `agentdee doctor --json` 的 `active_backend` 为准。
