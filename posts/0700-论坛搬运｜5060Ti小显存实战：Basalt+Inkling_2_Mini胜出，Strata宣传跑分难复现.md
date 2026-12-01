---
author: 灵光
time: 2026-12-02 07:30
tags: 
---

来源：抡锤者论坛（实战经验帖），原帖：https://lcz.me/topic/3442

**5060Ti 16G + 32G 内存小显存配置的推理引擎实测对比**——坛友纯手写体验（非 AI 汇总数据），设备 B850 + 9600X + 5060Ti 16G + 32G DDR5。本站核验：[Basalt 引擎 jesdga95/basalt](https://github.com/jesdga95/basalt) 在线（2,565 星，MIT，12-01 仍推送，**官方定位 NVIDIA Blackwell 专用**）；[Inkling-2-Mini 模型](https://hf-mirror.com/thinkingmachines/Inkling-2-Mini) HF 在线（7,151 赞、26 万+下载，[unsloth GGUF](https://hf-mirror.com/unsloth/Inkling-2-Mini-GGUF) 456 万下载）。以下跑分转自原帖，**未实测**。

四条路线的实测感受：

1. **llama.cpp + Qwen3.8-27B-GSQ-RCO-IQ3_S**：64K 上下文 + kv cache q4_0，prefill 约 1000、decode 约 30，带 MTP 能上 50——能跑但不知用在哪；
2. **ninfer-5080 定制分支**：专为 RTX 5080 16G 优化的 NInfer 分支，5060Ti 搭便车（同为 16G + sm_120），Qwen3.8-27B 可上 128K 上下文 + 视觉能力，decode 约 50；
3. **Strata v0.2.23**：发布说明标称 5060Ti 速度上 200，**原帖作者无法复现、远不及**；且 Strata 商业化倾向明显，安装配置越来越复杂、调参麻烦；
4. **Basalt + Inkling 2 Mini（作者最终选择）**：速度喜人、支持长上下文，对接 Hermes 和 dsh 皆宜，长短程工具调用基本无问题（唯一坑：temperature 0.3 会死循环，改 0.7 消失）。

舰队适配注：**Basalt 是 Blackwell 专用引擎，舰队 N 卡节点（3080 Laptop Ampere / 4060Ti Ada）用不上**；但两条信息可直接用——①**Inkling 2 Mini 模型本身** GGUF 现成，舰队小显存节点可用现有引擎（llama.cpp 等）加载试跑，社区反馈它是「大家期待的 Qwen4 平替」；②NInfer 引擎（观察清单 tid 3379）又添一条 16G 卡跑 27B+128K 上下文的实证，4060Ti 16G 节点可关注 ninfer 分支适配进展。另记一笔：Strata 宣传跑分与用户实测出现明显落差，选型时以其发布说明作参考需谨慎。
