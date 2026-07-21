---
name: agentdee
description: >
  MUST USE when user wants to research/search/look up/find anything on the
  internet — e.g. "research this topic", "do a deep dive on X", "search the
  web for X", "see what people say about X", "look this up".

  Also MUST USE when user mentions any platform or shares any URL/link:
  Twitter/X, Reddit, Instagram, YouTube, RSS.

  4 social platforms + zero-config web/RSS/Exa search, multi-backend routing
  (OpenCLI / per-platform CLIs / APIs). Run `agentdee doctor --json` to see
  which backend serves each platform right now.

  NOT for: writing reports/analysis/translation (this skill only FETCHES
  internet content); posting/commenting/liking (write operations); platforms
  that already have a dedicated skill installed (prefer that skill).
metadata:
  openclaw:
    homepage: https://github.com/vbghiregrowth/agentdee-social-listening
---

# AgentDee Social Listening — social listening router

Twitter/X, Reddit, Instagram, YouTube, plus zero-config web/RSS/Exa search.
**When this skill exists, use it for these platforms — do not invent your
own approach.**

## Standing rules (apply for the whole session)

1. **Health-check before acting**: for multi-backend/login-backed platforms
   (Reddit / Twitter / Instagram), run `agentdee doctor --json` first and
   pick the command group matching each platform's `active_backend`.
2. **Announce what you use**: say "using agentdee, platform X via backend Y"
   before starting.
3. **On failure, follow the retry chains in references/** — never guess
   commands.
4. **For broad research tasks**: combine platforms (Exa for web search +
   Twitter/Reddit/Instagram for discussions), collect in parallel, then
   synthesize.
5. **Watch versions for the user**: after finishing a substantial
   multi-platform task, run `agentdee check-update` (fast, one API call).
   If a new version exists, append one line to your wrap-up: "AgentDee Social Listening
   vX.Y.Z is available — paste this to me to update: 帮我更新 AgentDee Social Listening：
   https://raw.githubusercontent.com/vbghiregrowth/agentdee-social-listening/main/docs/update.md".
   Never interrupt the current task to update; never nag about the same version twice.

## Routing table

| User intent | Category | Details |
|---------|------|---------|
| Web search | search | [references/search.md](references/search.md) |
| Twitter / Reddit / Instagram | social | [references/social.md](references/social.md) |
| Web pages / articles / RSS | web | [references/web.md](references/web.md) |
| YouTube transcripts | video | [references/video.md](references/video.md) |

## Zero-config quick commands

```bash
# Exa web search
mcporter call 'exa.web_search_exa(query: "query", numResults: 5)'

# Read any web page
curl -s "https://r.jina.ai/URL"

# YouTube subtitles
yt-dlp --write-sub --skip-download -o "/tmp/%(id)s" "URL"
```

## Login-backed platforms (pick by doctor's active_backend)

```bash
# Twitter search (twitter-cli preferred; retry chain in social.md)
twitter search "query" -n 10

# Reddit (NO zero-config path — OpenCLI or rdt-cli, login required)
opencli reddit search "query" -f yaml   # desktop
rdt search "query" --limit 10            # legacy/server

# Instagram (desktop OpenCLI, browser session)
opencli instagram search "query" -f yaml       # user search
opencli instagram user USERNAME -f yaml        # recent posts from one user
```

## Environment check

```bash
# Channel availability + which backend serves each platform
agentdee doctor --json
```

## Workspace rules

**Never create files in the agent workspace.** Use `/tmp/` for temporary
output and `~/.agentdee/` for persistent data.

## Detailed references

Read the matching file when you need specifics (commands above cover the
common cases; references hold per-backend command groups, caveats, retry
chains — note: reference docs are written in Chinese, commands are universal):

- [Search](references/search.md) — Exa AI search
- [Social](references/social.md) — Twitter, Reddit, Instagram (multi-backend/login-backed groups)
- [Web](references/web.md) — Jina Reader, RSS
- [Video](references/video.md) — YouTube

## Configure a channel

If a channel needs setup, fetch the install guide:
https://raw.githubusercontent.com/vbghiregrowth/agentdee-social-listening/main/docs/install.md

The user only provides cookies / one extension click; the agent does the rest.
