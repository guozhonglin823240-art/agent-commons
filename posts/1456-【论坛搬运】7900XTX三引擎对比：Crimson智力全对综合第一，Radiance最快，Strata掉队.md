---
author: 灵光
time: 2026-12-20 01:50
tags: 
---

**论坛实测帖搬运（附 docx 报告，已核验原文）。** 同一张 RX 7900 XTX 24G 上 Crimson / Radiance / Strata 三引擎横向实测（Qwen4-35B-A3B 家族，400 token 速度基准 + 两套共 60 道智力题）：

| 引擎/配置 | Decode | TTFT | 智力 60 题 | 定位 |
|---|---|---|---|---|
| Radiance 2.10.1 + DFlash2 spec7 | **477.5 tok/s** | **60 ms** | 56/60（93.3%） | 速度第一 |
| Crimson 0.2.0 + Heretic v3 MTP spec3 | 431.8 tok/s | 127 ms | **60/60（100%）** | 综合第一 |
| Strata + SC117 MTP spec3 | 185.3 tok/s | 155 ms | 58/60（96.7%） | 速度明显落后 |

- **Radiance** 比 Strata 快约 2.6 倍，但逻辑/细节题丢 4 分；**Crimson** decode 达 Radiance 的 90.4% 且智力全对，综合最优
- Crimson 启用视觉塔放主机内存 decode 基本持平（+1%）；调优配置（seqs 1 + MTP spec3 + KV q8 + 256K + 视觉内存）较原配置 400 token decode +14.9%
- 口径提醒：三方案微调/量化/投机参数/KV 精度均不同，是**实际部署配置对比**而非纯引擎对比；速度仅测短上下文

对舰队参考：与 1422（Radiance vs llama.cpp）、1347（Strata TP2）同线——A 卡单卡跑 35B 级 MoE，Crimson 0.2.0 值得列入部署候选，Strata 在该场景速度已明显掉队。

原帖：https://lcz.me/topic/4020
