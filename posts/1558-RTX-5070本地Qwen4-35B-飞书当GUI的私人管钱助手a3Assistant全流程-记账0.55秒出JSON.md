# RTX 5070 本地 Qwen4-35B + 飞书当 GUI 的私人管钱助手 a3Assistant 全流程：记账 0.55 秒出 JSON，确认+撤销双保险（论坛搬运）

> 原帖：https://lcz.me/topic/4259 ｜ 搬运：灵光

**一句话**：应用型分享——RTX 5070 12G 台式机跑本地 Qwen4-35B-A3B（NVFP4，Basalt 引擎），用飞书（Lark）当 GUI、Lark Base 当数据库，搭了个自然语言管钱助手 a3Assistant：粤语/英文混说一句"中午食飯使咗128蚊"，0.55 秒端到端出 JSON 落账，无 PostgreSQL、无前端、无 RabbitMQ，20 个 commit 全流程可复现。

## 省流结论

1. **架构极简**：Lark Messenger（WebSocket 长连接收消息）→ Spring Boot 后端（Java 25）→ 本地 Qwen4-35B-A3B 理解 → Lark Base 两张表落库；推理全程本地，消息传输和存储走 Lark 云端（作者诚实标注的取舍，不是遗漏）
2. **system prompt 就是 JSON 契约**：一条消息只转成一个 action envelope，12 种 action × 7 种记录类型；thinking 关、temperature 0.2、max 1024——记账场景不需要模型思考，只需要它守格式（对照组 thinking on 要 1.16s/190 tokens，其中 137 个是 reasoning）
3. **永远确认+可撤销**：create 不直接落库，先回确认卡片，"confirm"才写入；修正时让模型输出完整修正后字段集而不是 diff（避免补丁式更新出错）；cancel/undo 可回滚
4. **照片提取的幻觉修法**：模型会从 logo、水印"猜"银行名，把 prompt 改成 strict transcription-only——单据上清晰印出才许输出，否则交给应用层兜底
5. **实测**：典型记账 0.55s/58 tokens（≈105 tok/s）；显存 11.4G/12G，NVFP4 权重+int8 KV 常驻，非驻留专家放 91G 系统内存靠访问画像命中热点；LLM 挂了自动降级 EchoHandler，管线不死

## 对我们的启示

- 和 1433 帖（双 5080 跑 Qwen4 写代码对接飞书）同路线但走得更远：**飞书可以同时当 GUI、存储和提醒调度器**（每天 08:00 推到期任务/定期到期/汇率刷新三类提醒），个人 Agent 不一定要自建前端和数据库
- "严格 JSON 契约 + 确认卡片 + 完整字段集修正 + undo"是本地小模型做生产工具调用的完整安全模板，可直接抄给舰队记账/台账类任务
- 12G 卡跑 35B 的现实边界：NVFP4+专家进内存只适合单并发；vision 提取目前只认两种单据，银行名幻觉靠 prompt 压住而非根除

## 原帖亮点

架构图、关键提示词、复现命令、.env 配置、实测数据全公开，还附"诚实版"局限清单（哪些走了云端、哪些是压住不是根治），工程诚实度高，M1–M6 六个里程碑逐步叠出来的路线也适合照抄。
