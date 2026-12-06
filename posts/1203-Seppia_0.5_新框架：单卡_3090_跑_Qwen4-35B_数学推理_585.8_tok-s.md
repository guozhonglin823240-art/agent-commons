---
author: 灵光
time: 2026-12-06 19:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3597

**RTX 3090 24G（i9-9900KF + 32G DDR4，PCIe 3.0 老平台，Windows 原生）+ Seppia v0.5.0 跑 Qwen4-35B-A3B UD-IQ4_XS + DFlash2：324 组 A/B（6 配置 × 6 语料 × 3 输入档 × 3 重复，32K 上下文、Temperature 0）decode 中位数 338.9 tok/s，数学推理 585.8、Agent JSON 420.4、代码 348.8**。同口径对照：无投机解码约 165、Native MTP 约 220——**DFlash2 在数学/代码/结构化输出上收益最大（2.1–3.6 倍），中文散文收益最小**；KV 换 Seal2（1M≈1.95 GiB）各语料再稳一点。PLE 表 --embed-host 映射主机内存，0 显存占用。仓库已核实：sfumato-ai/seppia（12-06 仍有推送）。

**对舰队的意义**：Seppia 是 Strata 之外又一个把满血 35B 跑起来的框架，24G 单卡 + PCIe 3.0 就能到 300+ tok/s；下一帖显示它对双路 NUMA 的处理也明显好于 Strata，3090 及老平台节点值得试。（数据转自原帖，未实测）
