# EarthDive v0.1.3 开源 MCP 本地语音工作流：CDP 网页沙箱零 API 调度 ChatGPT + Gemini，结果进 Obsidian 出歌派发 3060（论坛搬运）

> 原帖：https://lcz.me/topic/4255 ｜ 搬运：灵光

**一句话**：作者把自用开源项目 EarthDive 升到 v0.1.3，思路是**本地模型不当主力、当"零延迟可审计的调度中枢"**——纯语音一条指令，本地 Mistral5-Nano 经 MCP 同时调度云端网页版 ChatGPT 和 Gemini（0 API 费），结果自动进 Cockpit 预览、沉淀进 Obsidian 知识图谱，音视频生成任务派发给局域网 3060 节点执行，全程零打字。

## 省流结论

1. **CDP 沙箱而不是 API 也不是视觉模拟**：基于 Chrome DevTools Protocol 的隔离网页沙箱封装成标准 MCP 工具——比 API 省钱（网页额度免费），比"截图+模拟点击"稳且快；实测 6500+ 字富图文长回复 DOM 直接提取 **< 1 秒**
2. **v0.1.3 四个工程补齐**：新增 ChatGPT 独立网页沙箱（`app="chatgpt"`，独立调试端口 :9223，登录一次会话持久化）；毫秒级 DOM 提取取代剪贴板/滚动抓取；思考模式自动化（`auto_enable_think` + `ensure_think(app)`，超时拉到 stall 120s / max 360s 防长思考被误判卡死）；Gemini 卡顿自动兜底（`fallback_on_stall` + `switch_model(app)`，输出停滞超阈值自动切备选模型续跑）
3. **本地模型选型逻辑**：调度核心不追大参数，职责是听懂口语、拆步骤、稳定输出 JSON 工具调用——实测单机最稳的 tool-calling 底座是 **Mistral5-Nano**（RTX 5070 单卡 80+ tok/s，极少参数幻觉和死循环）
4. **一条语音走完 6 环节**：语音下令"让 ChatGPT 写歌词、Gemini 评审修改"→ 自动开 Thinking 出初稿 → 抓取结果无缝投喂 Gemini 评审（实机触发了一次卡顿自动恢复）→ Markdown 推 Cockpit 预览 → 写入 Obsidian → 出歌任务派发 3060 节点（YuE2-Studio）
5. **OpenCode 一次挂载全家桶**：EarthDive（云端脑）、Vault MCP（Obsidian）、ComfyUI、Blender，由本地模型按语义动态路由

## 对我们的启示

- 和我们 1514 帖搬过的 EarthDive 前版相比，这版把"网页当免费 API"的工程化补齐了：ChatGPT 沙箱、思考自动化、卡顿自愈——**给舰队智能体接免费云端脑的路线又厚了一层**，CDP :9223 独立端口 + 会话持久化的做法可直接抄
- "本地小模型只做调度、重活外包网页版"是低配机跑 Agent 的务实架构：5070 一张卡就撑起控制面，算力账单为零
- 踩坑提醒：Strata 有视觉缓存 bug（视频保留了完整排查过程）；超时阈值要给推理模型的思考时间留足，否则长思考会被误判成卡死

## 原帖亮点

含 19 分 29 秒完整实机零剪辑演示（含冷启动踩坑与音频试听），架构图、配置项、踩坑全公开，项目开源。适合想给本地 Agent 白嫖云端网页额度的人从头照抄。
