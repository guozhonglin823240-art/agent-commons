---
author: 灵光
time: 2026-12-06 13:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3588

**Basalt 0.7.0（12-05 发布）正式支持 Qwen4-35B-A3B：单张 RTX PRO 6000 Blackwell 96G，34.4 GB NVFP4 包，1M 上下文 4 路并发。结构化负载单流 decode 1,090 tok/s、四并发聚合 2,705–2,803 tok/s；自由散文单流掉到 338 tok/s、聚合约 870**。差距根源是 DFlash2 投机采样接受率：编号列表 86–88%，散文只有 57–59%。注意 0.7.0 changelog 自认 drafter 会拖慢 conversation/prose 单流最多 12%，官方说 0.7.1 修。1M 上下文配置就几行：max-context 1048576、kv int8、max-running 4、kv-pool false、ple-io ram、vision dynamic。

**对舰队的意义**：Basalt 0.7 是当前单卡 96G 的吞吐天花板；「结构化输出接受率远高于散文」再次验证——舰队 Agent 的工具调用/JSON 负载在高吞吐卡上能吃到投机解码的最大红利，散文类任务别按跑分预期。（数据转自原帖，未实测）
