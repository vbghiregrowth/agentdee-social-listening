<h1 align="center">👁️ AgentDee Social Listening</h1>

<p align="center">
  <strong>Give your AI Agent one-click access to Twitter/X, Reddit, Instagram, and YouTube</strong>
</p>

<p align="center">
  Free, self-hosted social listening for AI agents. Your login sessions and cookies never leave your own machine.
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge" alt="MIT License"></a>
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.10+-green.svg?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.10+"></a>
  <a href="https://github.com/vbghiregrowth/agentdee-social-listening/stargazers"><img src="https://img.shields.io/github/stars/vbghiregrowth/agentdee-social-listening?style=for-the-badge" alt="GitHub Stars"></a>
</p>

<p align="center">
  <a href="#quick-start">Quick Start</a> · <a href="#supported-platforms">Platforms</a> · <a href="#design-philosophy">Design</a> · <a href="#security">Security</a>
</p>

---

## Why AgentDee Social Listening?

AI agents can already write code, edit docs, and manage projects — but ask one to go check what people are saying on social media, and it gets stuck:

- 🐦 "Search Twitter for what people think of this product" → **can't**, the Twitter API is a paid product
- 📖 "Check Reddit for anyone hitting this same bug" → **403 blocked**, server IPs get rejected
- 📷 "See what this brand's Instagram audience is saying" → **can't open it**, login required
- 📺 "Summarize this YouTube video" → works, but pulling clean transcripts takes setup
- 🌐 "What does this page actually say?" → gets back a pile of raw HTML

**None of this is hard — it just takes configuration.** Every platform has its own hurdle: a paid API, a block to route around, a login to hold, data to clean up. AgentDee Social Listening turns the whole thing into one sentence:

```
Install AgentDee Social Listening: https://raw.githubusercontent.com/vbghiregrowth/agentdee-social-listening/main/docs/install.md
```

Paste that to your agent. A few minutes later it can read tweets, search Reddit, pull Instagram profiles, and read YouTube transcripts.

**Already installed? Updating is one sentence too:**

```
Update AgentDee Social Listening: https://raw.githubusercontent.com/vbghiregrowth/agentdee-social-listening/main/docs/update.md
```

### ✅ Before you start

| | |
|---|---|
| 💰 **Completely free** | Every backend tool is open source and every API is free. The only possible cost is a server proxy (~$1/month) — local machines don't need one |
| 🔒 **Self-hosted, private by design** | You run this on your own machine. Your cookies and login sessions stay local — this project never centralizes anyone's credentials |
| 🔄 **Backends evolve, your setup doesn't** | Each platform routes through a primary + fallback backend list. When one breaks, we switch the order — you don't touch anything |
| 🤖 **Works with any agent** | Claude Code, OpenClaw, Cursor, Windsurf — anything that can run a shell command |
| 🩺 **Built-in diagnostics** | `agentdee doctor` — one command shows what's working, what isn't, and how to fix it |

---

## Supported Platforms

| Platform | Works out of the box | Unlocks with setup | How to configure |
|------|---------|-----------|-------|
| 🌐 **Web** | Read any page | — | No setup |
| 📺 **YouTube** | Subtitle extraction + video search | — | No setup |
| 📡 **RSS** | Read any RSS/Atom feed | — | No setup |
| 🔍 **Web search** | — | Semantic search across the web | Auto-configured (free MCP, no key) |
| 🐦 **Twitter/X** | Read a single tweet | Search, timelines, long-form articles | Tell your agent "set up Twitter" |
| 📖 **Reddit** | — (no zero-config path — anonymous access is blocked) | Search + read posts and comments | Desktop: OpenCLI (reuses your browser session); or rdt-cli + cookie |
| 📷 **Instagram** | — | User search, profiles, recent posts, explore | Desktop: OpenCLI (reuses your browser session) |

> **Not sure how to configure something?** Just tell your agent "set up X" — it knows what's needed and will walk you through it.
>
> 🍪 For platforms that need a login (Twitter, Reddit, Instagram), log in with your own browser first. OpenCLI reuses that session; only the legacy CLI fallbacks need a Cookie-Editor export.
>
> 🔒 Cookies and tokens stay on your machine at `~/.agentdee/config.yaml` — never uploaded, never sent anywhere else.

---

## Quick Start

> ⚠️ **OpenClaw users: enable `exec` permission first**
>
> AgentDee Social Listening needs the agent to run shell commands (`pip install`, `mcporter`, `twitter`, etc.). If your OpenClaw setup uses the default `messaging` tool profile, the agent can't run them. **Enable exec before installing:**
>
> ```bash
> openclaw config set tools.profile "coding"
> ```
> Or set `"tools": { "profile": "coding" }` in `~/.openclaw/openclaw.json`, then restart the gateway (`openclaw gateway restart`) and start a new conversation. Other platforms (Claude Code, Cursor, Windsurf, etc.) aren't affected.

Copy this to your AI agent (Claude Code, OpenClaw, Cursor, etc.):

```
Install AgentDee Social Listening: https://raw.githubusercontent.com/vbghiregrowth/agentdee-social-listening/main/docs/install.md
```

That's it. The agent handles the rest.

> 🔄 **Already installed?** Updating is one sentence:
> ```
> Update AgentDee Social Listening: https://raw.githubusercontent.com/vbghiregrowth/agentdee-social-listening/main/docs/update.md
> ```

> 🛡️ **Worried about safety?** Use safe mode — it won't auto-install system packages, it only tells you what's needed:
> ```
> Install AgentDee Social Listening (safe mode): https://raw.githubusercontent.com/vbghiregrowth/agentdee-social-listening/main/docs/install.md
> Use the --safe flag during install
> ```

<details>
<summary>What does it actually do? (click to expand)</summary>

1. **Installs the CLI** — `pip install` sets up the `agentdee` command (bundles yt-dlp, feedparser)
2. **Installs system basics** — detects and installs Node.js, mcporter as needed
3. **Configures search** — connects Exa via MCP (free, no API key)
4. **Detects your environment** — local machine vs. server, and adjusts advice accordingly
5. **Registers SKILL.md** — installs a usage guide in your agent's skills directory, so future "check Twitter", "search Reddit", "look at this Instagram" requests are handled automatically
6. **Asks before unlocking login-backed platforms** — Twitter, Reddit, and Instagram need a login, so the agent asks which ones you want before installing them

Once installed, `agentdee doctor` gives you a one-command status report for every channel.
</details>

<details>
<summary>Manual install</summary>

```bash
pip install https://github.com/vbghiregrowth/agentdee-social-listening/archive/main.zip
agentdee install --env=auto
```
</details>

---

## Works Out of the Box

No configuration needed — just tell your agent:

- "Read this link" → `curl https://r.jina.ai/URL` reads any web page
- "What does this YouTube video cover?" → `yt-dlp` pulls the transcript
- "Search the web for X" → Exa semantic search
- "Subscribe me to this RSS feed" → `feedparser`

**No commands to memorize.** The agent reads SKILL.md and knows what to call. For login-backed platforms (Twitter, Reddit, Instagram), tell your agent "set up X" and it unlocks the rest.

---

## Capability Boundary: Reading vs. Operating

Some tasks go beyond "reading": operating a logged-in page, submitting forms, isolating multiple accounts, running parallel browser sessions, or handling login/verification/rate-limit friction inside an automation. For that kind of "hands-on" browser work, pair AgentDee Social Listening with a browser automation tool such as [BrowserAct](https://www.browseract.com/) — prebuilt platform skills for Claude Code, OpenClaw, Cursor, and other mainstream agents.

---

## Design Philosophy

**AgentDee Social Listening is a capability layer, not another wrapper.**

It sits one level above the actual implementation: it handles **selection, installation, health checks, and routing** — not the reading itself. Reading is done by the agent calling upstream tools directly; there's no wrapper layer in between.

Every time you set up a new agent, you burn time hunting for tools, installing dependencies, and debugging configs. AgentDee Social Listening does one thing: **picks the most reliable access path for each platform, installs it, and health-checks it — for you.** When an access path breaks, we swap in the next one; you don't have to notice.

### 🔌 Every platform = an ordered primary + fallback backend list

Switching access paths means reordering a list, not rewriting code. `agentdee doctor` tells you **which backend each platform is currently using**.

```
channels/
├── web.py          → Jina Reader
├── twitter.py      → twitter-cli ▸ OpenCLI ▸ bird
├── youtube.py      → yt-dlp
├── reddit.py       → OpenCLI ▸ rdt-cli (no zero-config path, login required)
├── instagram.py    → OpenCLI (desktop browser session)
├── rss.py          → feedparser
├── exa_search.py   → Exa via mcporter
└── __init__.py     → channel registry (used by doctor)
```

Each channel file **actually probes** its candidate backends in order (not just checking a command exists) — the first fully working one is selected as active, and broken ones come with a fix prescription. The actual reading and searching is done by the agent calling the upstream tool directly.

### Current backend choices

| Scenario | Primary | Fallback | Why |
|------|------|------|-----------|
| Read web pages | [Jina Reader](https://github.com/jina-ai/reader) | — | Free, no API key |
| Read tweets | [twitter-cli](https://github.com/public-clis/twitter-cli) | [OpenCLI](https://github.com/jackwener/opencli) | Reliable search in practice; OpenCLI falls back to your browser session |
| Reddit | [OpenCLI](https://github.com/jackwener/opencli) (desktop) | [rdt-cli](https://github.com/public-clis/rdt-cli) | Anonymous access is blocked and the official API is approval-gated — a logged-in session is the only route left |
| Instagram | [OpenCLI](https://github.com/jackwener/opencli) (desktop) | — | Scraper-style paths (instaloader etc.) are unstable; OpenCLI reuses a real, already-logged-in browser session |
| YouTube subtitles + search | [yt-dlp](https://github.com/yt-dlp/yt-dlp) | — | The best tool for YouTube specifically |
| Web search | [Exa](https://exa.ai) via [mcporter](https://github.com/nicobailon/mcporter) | — | AI semantic search, MCP integration, no API key |
| Read RSS | [feedparser](https://github.com/kurtmckee/feedparser) | — | Python ecosystem standard |

> 📌 These are the *current* choices, re-verified regularly against the real platforms. When a path breaks we switch to the next one — `agentdee doctor` always tells you which is active right now.

---

## Security

AgentDee Social Listening is designed with security as a first-class concern:

| Measure | Detail |
|------|------|
| 🔒 **Local-only credentials** | Cookies and tokens are stored only on your own machine, at `~/.agentdee/config.yaml`, with `600` file permissions (owner-only). Never uploaded, never centralized |
| 🛡️ **Safe mode** | `agentdee install --safe` never auto-modifies your system — it lists what's needed and lets you decide |
| 👀 **Fully open source** | The code is transparent and auditable. Every dependency it installs is open source too |
| 🔍 **Dry run** | `agentdee install --dry-run` previews every action without making any changes |
| 🧩 **Pluggable architecture** | Don't trust a component? Swap out that one channel file — it won't affect the others |

### 🍪 Cookie safety

> ⚠️ **Account-risk note:** Using a cookie-authenticated login (Twitter, Reddit, Instagram) through a script or CLI **carries some risk of platform detection**. Use a **secondary account**, not your primary one, for these integrations.

Two reasons:
1. **Ban risk** — platforms may flag non-browser API-style calls and rate-limit or suspend the account
2. **Blast-radius control** — a cookie is equivalent to full login access; using a secondary account limits the damage if it ever leaks

### 📦 Install modes

| Mode | Command | Best for |
|------|------|---------|
| Full auto (default) | `agentdee install --env=auto` | Personal machines, dev environments |
| Safe mode | `agentdee install --env=auto --safe` | Production servers, shared machines |
| Preview only | `agentdee install --env=auto --dry-run` | Seeing what would happen first |

### 🗑️ Uninstall

```bash
agentdee uninstall
```

Removes: `~/.agentdee/` (all tokens/cookies), skill files registered with your agent(s), and any mcporter MCP entries.

```bash
# Preview only, nothing removed
agentdee uninstall --dry-run

# Remove skill files only, keep config/tokens (for a clean reinstall)
agentdee uninstall --keep-config
```

To remove the Python package itself: `pip uninstall agentdee-social-listening`

---

## Acknowledgments

AgentDee Social Listening is a rebranded, trimmed fork of [Agent Reach](https://github.com/Panniantong/agent-reach) by Panniantong, used under the MIT License. It keeps the four social-listening-relevant channels (Twitter/X, Reddit, Instagram, YouTube) plus the zero-config web/RSS/Exa search infrastructure, and drops the rest.

Backend tools this project routes to: [OpenCLI](https://github.com/jackwener/opencli) · [twitter-cli](https://github.com/public-clis/twitter-cli) · [rdt-cli](https://github.com/public-clis/rdt-cli) · [yt-dlp](https://github.com/yt-dlp/yt-dlp) · [Jina Reader](https://github.com/jina-ai/reader) · [Exa](https://exa.ai) · [mcporter](https://github.com/nicobailon/mcporter) · [feedparser](https://github.com/kurtmckee/feedparser)

Bug reports and feature requests: [GitHub Issues](https://github.com/vbghiregrowth/agentdee-social-listening/issues).

---

## Made by AgentDee

This tool is free, always will be, and there's no catch — no email required, no telemetry, nothing phoning home. We built it because we needed it ourselves and figured other teams doing social listening would too.

[AgentDee](https://hiregrowth.ai) is an AI-native performance marketing agency. If you're trying to turn "what are people saying about us online" into an actual growth motion — not just a dashboard — that's the kind of work we do.

- 🌐 **Site:** [hiregrowth.ai](https://hiregrowth.ai)
- ✉️ **Email:** [hello@hiregrowth.ai](mailto:hello@hiregrowth.ai)
- 💼 **LinkedIn:** [AgentDee](https://www.linkedin.com/company/hiregrowth)
- 🐛 **Tool bugs/features:** [GitHub Issues](https://github.com/vbghiregrowth/agentdee-social-listening/issues) (please don't email us bug reports — issues get tracked, emails get lost)

## License

[MIT](LICENSE)

## Related tools by AgentDee

- [SEO Lite Checker](https://github.com/vbghiregrowth/seo-lite-checker): Free SEO and AI search (AEO/GEO) audit, 16 fixes per site
- [AI Visibility Check](https://github.com/vbghiregrowth/ai-visibility-check): Does ChatGPT, Gemini or Claude recommend a business? Branded PDF report
- [LLM Analytics Dashboard](https://github.com/vbghiregrowth/llm-analytics-dashboard): Traffic from ChatGPT, Claude, Perplexity and more, from GA4 and Search Console

Built by [AgentDee](https://agentdee.ai).
