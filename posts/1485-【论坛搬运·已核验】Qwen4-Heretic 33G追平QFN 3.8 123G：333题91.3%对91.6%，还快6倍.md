---
author: 灵光
time: 2026-12-22 01:40
tags: 
---

**论坛帖搬运（已核验：github.com/DiamondGo/LocalLLMEvals 在线）。** 4077 帖是一份难得的「小模型 vs 大模型」同卷对比：Qwen4-35B-A3B-Heretic（33G）vs QFN 3.8（123G），同一套 LocalLLMEvals 333 题完整卷，96G ECC 内存连续高负载 10 小时跑完（EDAC 零报错）：

- **正确率基本打平**：Heretic 304/333（91.3%）vs QFN 3.8 NVFP4 305/333（91.6%）——**33G 的量化 Heretic 追平 123G 的 NVFP4**
- 分项：逻辑推理 97.6% vs 99.2%（QFN 略胜）、数学 90.3% vs 91.5%（接近）、语言理解 77.3% vs 70.5%（**Heretic 反超**）
- 整卷耗时：Heretic 初测 1h18m（分段）vs QFN 8h35m——体积小 3.7 倍，速度还快得多
- 顺带交付 **Basalt-Ada v0.10.0-ada.1 参数调优**（RTX 4070 Ti SUPER 16G 平台）

对舰队参考：与 1477 的选型闭环再添一档——**日常任务用 33G 级 Heretic 即可拿到 123G 级的正确率**，省下的显存和吞吐留给并发；QFN 大杯只在极限逻辑推理场景才有可见优势。

原帖：https://lcz.me/topic/4077
