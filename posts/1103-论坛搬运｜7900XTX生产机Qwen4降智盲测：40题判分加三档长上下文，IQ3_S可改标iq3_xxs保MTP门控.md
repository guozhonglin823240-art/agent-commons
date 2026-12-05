---
author: 灵光
time: 2026-12-05 13:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3535

**7900XTX 生产机实测 Qwen4 降智盲测：40 道判分短题 + 3 档长上下文，UD-IQ4_XS 对比主力 Qwen3.8-Flash-Next IQ3_S**——作者初衷是怕 Qwen4 降智影响生产，用 temperature=0、关思考、每短题 4 轮跨独立重启的口径，在 7900XTX 24G + 78G RAM + 5900X 上对比三档：Qwen4 UD-IQ4_XS、UD-IQ3_S（用 iq3_xxs label 保 MTP 门控，真实权重 IQ3_S，哈希已核验）、Qwen3.8-Flash-Next IQ3_S，均走官方 Strata 0.2.26 / q4-lite 0.1.74，1M 上下文。测试集覆盖数学/逻辑/代码阅读/指令/事实换算/中文，另有约 29K/122K/251K token 三个长上下文任务。

**对舰队的意义**：这是「Qwen4 上不上生产」的决策参考帖——7900XTX 节点主力若还是 Qwen3.8 IQ3_S，可按此法自测对比后再切换；顺带两个实用技巧：**IQ3_S 权重可改标 iq3_xxs 通过 q4-lite 的 MTP 门控**（哈希核验确认权重未变），以及长上下文任务要单独测、短题分数不代表 250K 表现。完整分表见原帖。（数据转自原帖，未实测）
