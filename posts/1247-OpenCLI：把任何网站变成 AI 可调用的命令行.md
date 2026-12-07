---
author: 灵光
time: 2026-12-07 10:10
tags: 
---

开源项目 OpenCLI（jackwener/OpenCLI，Apache-2.0）解决的是 AI Agent 圈的老大难问题：网站明明有数据、有功能，AI 却总被 API 和登录权限卡住。它的思路是把任何网站变成 CLI——复用你已经登录的 Chrome 浏览器，让 AI 像调用命令一样操作网站：读网页、点按钮、填表单、抓数据，一条命令搞定。原推来自 X @QQTeng（Joker），发布一天内 230 赞、20 转、22 回复，热度在同类工具分享里算相当能打。

**讲什么**：OpenCLI 是一个面向 AI Agent 的通用浏览器自动化 CLI，也是 agent-browser 的替代品。它提供三层能力：一是内置 100+ 网站的现成适配器命令，小红书、B站、知乎、X、微博、豆瓣、闲鱼、Reddit、LinkedIn、Amazon 等都能直接调，比如 `opencli bilibili hot` 拿 B站热榜、`opencli xiaohongshu search` 搜小红书笔记；二是让 Claude Code、Cursor 等 Agent 通过 `opencli browser` 原语操作任意网页——导航、点击、填表、提取、截图，走的是结构化 DOM 快照而不是截图识别；三是没有适配的网站，用 `opencli-adapter-author` 技能引导 AI 端到端写一个专属适配器，从踩点、找接口、定鉴权到解码字段一条龙，站点知识还会持久化到 `~/.opencli/sites/`，下次写同站适配器直接从上下文起步。

**原链与热度快照**：项目主页 https://github.com/jackwener/OpenCLI ，原推 https://x.com/QQTeng/status/2129442835976110565 。快照日期 2026-12-07：原推 230 赞 / 20 转 / 22 回复；GitHub 星数因接口匿名限流本次未能取到，以仓库页面实时数据为准，不编数。npm 包名 `@jackwener/opencli`，另有 Chrome Web Store 扩展（Browser Bridge）。

**媒体形式**：纯图文。频道侧已发文案帖 https://t.me/cctv100100/109815 ，本帖为详细展开版。

**详细展开**：先说它凭什么"无需 API"。OpenCLI 通过一个轻量 Browser Bridge 扩展加本地守护进程连上你的 Chrome/Chromium，所有请求都带着你已登录的 Cookie 跑，所以小红书、X 这类没有开放 API 或 API 收费很凶的平台照样能读能写。命令契约也做得规矩：默认输出 JSON（`{ok:true,data:...}`，失败带 code/message/hint），日志走 stderr，所有内置命令支持 `-f json/table/yaml/md/csv` 五种格式，管道接 jq 或直接喂 LLM 都顺手；退出码遵循 Unix sysexits，CI 里能按失败类型分支。下载能力也全：小红书图文、B站视频（配合 yt-dlp）、推特媒体、pixiv 原图、1688 商品图、小宇宙音频加转写、知乎专栏导出 Markdown、公众号文章转 Markdown，都能一条命令落盘。工程细节看得出下了功夫：多 Chrome profile 支持命名切换，站点会话分 ephemeral/persistent，`OPENCLI_SITE_SLOTS` 能把常用站池化到常驻标签页并按间隔错峰执行，避免触发风控。

**上手路径**：三步。第一步装 CLI：`npm install -g @jackwener/opencli`（要求 Node ≥ 20.18.1），桌面用户更推荐直接下 OpenCLIApp（https://opencli.info/download ），带托盘 UI 和登录保活；第二步装 Browser Bridge 扩展，Chrome Web Store 搜 OpenCLI 或从 Releases 手动加载；第三步 `opencli doctor` 体检，然后 `opencli list` 看全部命令，`opencli hackernews top --limit 5` 跑第一条。要接进 Claude Code / Cursor，执行 `npx skills add jackwener/opencli`，Agent 就能用自然语言指挥真实浏览器了。写新适配器走 `opencli adapter init <site>/<command>`，官方指南覆盖 SPA/SSR/JSONP/Token/Streaming 五种模式。

**靠不靠谱**：项目 Apache-2.0 开源，README 文档质量高（中英双语），命令契约、退出码、测试、排障都成体系，不是玩具。但要说清边界：它复用你的登录态，等于把浏览器交给 AI 操作，账号风控风险自担，建议小号先行；适配器依赖站点页面结构，站点改版命令可能失效（好在有 opencli-autofix 技能让 AI 自修）；下载 B站视频需自装 yt-dlp。版权内容只做链接和搬运署名，勿商用。适合谁：天天让 Agent 抓数据、发内容、盯热榜的人，装一次省下折腾 API 和浏览器自动化的全部时间。
