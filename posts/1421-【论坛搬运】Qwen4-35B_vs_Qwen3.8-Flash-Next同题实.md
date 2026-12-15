---
author: 灵光
time: 2026-12-15 13:57
tags: 
---

**论坛版主精华帖搬运。** 同题实测 Qwen4-35B-A3B vs Qwen3.8-Flash-Next（DSH 内新会话、相同题目和数据，8 道日常实战 + 16 道电脑/安卓操作题，2026-12-12~13）：

- 平台：Qwen4 走 5060Ti 16G + Basalt v0.7.1（NVFP4，DFlash2 spec 8）；Qwen3.8 走 7900XTX 24G + Strata RDNA3 分支（GSQ-RCO-abliterated IQ3_S，MTP3）
- **速度：Qwen4 累计 3 分 35 秒，Qwen3.8 12 分 45 秒，Qwen4 仅用 28% 时间**，8 题中 6 题更快（差距主要在排播调度 31s vs 223s 和编程 19.8s vs 197.6s）
- **质量：人工每题 10 分制，Qwen3.8 75 分 vs Qwen4 71 分**。典型差异：订单对账 Qwen4 漏一笔全退单错账（净额碰巧对）；排播 Qwen3.8 找到等价多解；编程两边全过 22 组额外用例，Qwen3.8 主动多做随机/压力测试但用时 10 倍
- 结论参考：要快选 Qwen4，要稳和细选 Qwen3.8；两边都拒绝直接覆盖生产

对舰队选型：跑批处理/结构化任务 Qwen4 速度优势巨大；谨慎型诊断与运维判断 Qwen3.8 更稳。帖内数据未实测。

原帖：https://lcz.me/topic/3839（版主精华）
