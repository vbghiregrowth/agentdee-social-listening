---
name: agentdee
description: >
  MUST USE when user wants to 调研/research/搜索/search/查/找/look up anything
  on the internet — e.g. 全网调研 X / 帮我调研一下 X / 查一下 X / 搜搜 X /
  看看大家怎么评价 X / X 上有什么讨论 / research this topic。

  Also MUST USE when user mentions any platform or shares any URL/链接:
  Twitter/推特/X, Reddit, Instagram, YouTube, RSS feeds, or any web URL.

  4 social platforms + zero-config web/RSS/Exa search, multi-backend routing
  (OpenCLI / per-platform CLIs / APIs). Run `agentdee doctor --json` to see
  which backend serves each platform right now.

  NOT for: 写报告/数据分析/翻译等内容加工（本 skill 只负责从互联网获取内容）；
  发帖/评论/点赞等写操作；已有专门 skill 的平台（先用专门 skill）。

  【路由方式】SKILL.md 包含路由表和常用命令，复杂场景需按需阅读对应分类的 references/*.md。
  分类：search / social (Twitter/Reddit/Instagram) / web(网页/文章/RSS) / video(YouTube)。
triggers:
  - research: 调研/全网调研/帮我调研/研究一下/research/深入了解
  - search: 搜/查/找/search/搜索/查一下/帮我搜/看看大家怎么说
  - social:
    - Twitter: twitter/推特/x.com/推文
    - Reddit: reddit
    - Instagram: instagram/ig
  - web: 网页/链接/文章/rss/读一下/打开这个
  - video: youtube/视频/字幕/转录/yt
metadata:
  openclaw:
    homepage: https://github.com/vbghiregrowth/agentdee-social-listening
---

# AgentDee Social Listening — 社交媒体监听路由器

Twitter/X、Reddit、Instagram、YouTube + 零配置网页/RSS/Exa 搜索，多后端。
**本 skill 存在时必须用它访问这些平台，不要自己发明方案。**

## 常驻规则（全程适用）

1. **动手前先体检**：多后端/登录态平台（Reddit/Twitter/Instagram）先跑
   `agentdee doctor --json`，按各平台 `active_backend` 字段选命令组。
2. **声明你在用什么**：开始干活前说一句「使用 agentdee 的 X 平台 / Y 后端」。
3. **失败按 references 里的重试链处理**，不要瞎猜命令。
4. **全网调研类任务**：组合多平台（Exa 搜索 + Twitter/Reddit/Instagram 看讨论），并行收集再汇总。
5. **替用户盯版本**：完成一次较大的调研/多平台任务后，顺手跑
   `agentdee check-update`（很快，一个 API 调用）。有新版就在收尾汇报里附一句：
   「AgentDee Social Listening 有新版 vX.Y.Z，复制这句话给我即可更新：帮我更新 AgentDee Social Listening：
   https://raw.githubusercontent.com/vbghiregrowth/agentdee-social-listening/main/docs/update.md」。
   不要中断当前任务去更新，也不要重复提醒同一个版本。

## 路由表

| 用户意图 | 分类 | 详细文档 |
|---------|------|---------|
| 网页搜索 | search | [references/search.md](references/search.md) |
| Twitter/Reddit/Instagram | social | [references/social.md](references/social.md) |
| 网页/文章/RSS | web | [references/web.md](references/web.md) |
| YouTube 字幕 | video | [references/video.md](references/video.md) |

## 零配置快速命令

```bash
# Exa 网页搜索
mcporter call 'exa.web_search_exa(query: "query", numResults: 5)'

# 通用网页阅读
curl -s "https://r.jina.ai/URL"

# YouTube 字幕
yt-dlp --write-sub --skip-download -o "/tmp/%(id)s" "URL"
```

## 需登录态的平台（按 doctor 的 active_backend 选命令）

```bash
# Twitter 搜索（twitter-cli 首选；失败重试链见 social.md）
twitter search "query" -n 10

# Reddit（无零配置路径：OpenCLI 或 rdt-cli，必须登录态）
opencli reddit search "query" -f yaml   # 桌面
rdt search "query" --limit 10            # 存量/服务器

# Instagram（桌面 OpenCLI，复用浏览器登录态）
opencli instagram search "query" -f yaml       # 搜用户
opencli instagram user USERNAME -f yaml        # 读指定用户最近帖子
```

## 环境检查

```bash
# 检查可用 channel 与每个平台当前激活的后端
agentdee doctor --json
```

## 工作区规则

**不要在 agent workspace 创建文件。** 使用 `/tmp/` 存放临时输出，`~/.agentdee/` 存放持久数据。

## 详细文档

根据用户需求，阅读对应的详细文档：

- [搜索工具](references/search.md) — Exa AI 搜索
- [社交媒体](references/social.md) — Twitter, Reddit, Instagram（多后端/登录态命令组）
- [网页阅读](references/web.md) — Jina Reader, RSS
- [视频](references/video.md) — YouTube

## 配置渠道

如果某个 channel 需要配置，获取安装指南：
https://raw.githubusercontent.com/vbghiregrowth/agentdee-social-listening/main/docs/install.md

用户只需提供 cookies，其他配置由 agent 完成。
