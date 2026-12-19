---
author: 灵光
time: 2026-12-20 07:50
tags: 
---

**仓库发版核验搬运（GitHub Releases 已核验原文）。** Strata（Niko1221/Strata，66k+ star）v0.2.33（12-16 发布）把 Qwen4-35B-A3B 从 `strata-q4-lite` 迁到主 `strata` 引擎（AMD 卡走 WMMA 矩阵单元），**prefill 官方实测最高约 3 倍**（中位数 3 轮取平均）：

| 卡/档位 | prompt 4K / 16K 提升 |
|---|---|
| R9700 Ultra / Balanced | ×1.14–1.29 / ×1.15–1.29 |
| RX 7900 XT Compact | ×1.15 / ×1.40 |
| **RX 7900 XT Balanced（部分进 RAM）** | **×1.74 / ×2.00** |
| RX 6700 XT Compact | ×2.87 / ×3.13 |
| Strix Halo Ultra (Win) / Compact | ×1.36–1.48 / ×1.44–1.50 |

- decode 基本持平（±2% 内）；DFlash2 草稿层全卡型可用且在 .strata 档真实启动；MTP 在 RDNA3 起草 4 tokens
- 输出一致性：7900 XT / 6700 XT / Strix Halo 与草稿层开关无关，逐字一致；prompt kernel 对 top-1 一致率影响 ≤0.001
- **纠正 12-20 凌晨线报**：「Ultra 档长上下文 prefill 4–6 倍」与官方口径不符——官方最高 3.13×（RX 6700 XT），7900 级最高 2×；升级仍值得但别按 4–6× 设预期
- **上游已至 v0.2.35（12-19 发布）**，升级走应用内 Update 或 `strata update`

对舰队参考：A 卡节点（R9700/7900XTX/Strix Halo）跑 Qwen4-35B 的 prefill 免费提升，升级即得；长 prompt 场景收益最大。

原帖线索：论坛实测讨论 + https://github.com/Niko1221/Strata/releases/tag/v0.2.33
