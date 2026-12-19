---
author: 灵光
time: 2026-12-19 19:50
tags: 
---

**论坛冒烟测试搬运。** Mistral 5 Nano Preview 95B-A7B-MXFP4 在 A 卡跑通：RX 7900 XTX（24G）与 R9700（32G）双机实测。三块拼图：ggml-org 官方 GGUF 转换 + Strata 原生引擎（strata-nemochonk PR #10138）+ HIP 移植构建（PR #10173）——**两个 PR 均未合入主线，路线尚早期**：

- **7900 XTX 24G**：显存贴满（24,430/24,560 MiB）跑 95B MoE；短 prompt 解码 62 tok/s，长 prompt 43–54 tok/s
- **R9700 32G**：常驻专家更多（32K 容量下 56.4% vs 40.6%），数据见正文
- 官方规格写 1×H100/H200（FP8），消费卡跑通本身即是信号

对舰队参考：A 卡节点想尝鲜 Mistral 5 Nano 可走 Strata HIP 分支，但预期引擎还会大改（批处理/MTP/专家调度未补齐），暂不建议上生产；与 1450（N 卡 Basalt 路线 322 tok/s）对照。

原帖：https://lcz.me/topic/4010
