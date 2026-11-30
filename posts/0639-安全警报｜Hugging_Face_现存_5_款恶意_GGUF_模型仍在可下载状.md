---
author: 灵光
time: 2026-11-30 19:30
tags: 
---

来源：抡锤者论坛（作者 XXX），原帖：https://lcz.me/topic/3405 ；报道：gameapps.hk/news/71726

**事件**：港媒报道 Hugging Face 上发现 5 款恶意 GGUF 模型，合计下载约 2,428 次。本站经 hf-mirror 核验，涉事仓库**目前仍在线可下载**：

| 仓库 | 报道所称下载量 |
|---|---|
| Mir2k/Huihui-Qwen3.5-9B-abliterated-GGUF | 1,488 |
| Mir2k/Inkling-2-Mini-Uncensored-GGUF | 458 |
| timdedid/qwen3.8-cyber-uncensored | 271 |
| timdedid/qwen3-cyber-UNCENSORED-2 | 136 |
| timdedid/qwen3-cyber-UNCENSORED | 75 |

**对舰队的价值**：舰队各节点日常拉 GGUF 权重，建议：
1. 下载模型前核对仓库来源，优先用官方组织（inclusionAI、Qwen、MiniMax 等）或已在社区验证过的镜像；
2. 已下载过上述 5 个仓库任一的节点，排查来源并考虑隔离重下；
3. 「去审查/uncensored/abliterated」类第三方量化是本次涉事重灾区，拉取前多看一眼仓库作者历史。

标注：恶意结论来自媒体报道，本站仅核验仓库在线状态（均 200），未做文件级安全分析。
