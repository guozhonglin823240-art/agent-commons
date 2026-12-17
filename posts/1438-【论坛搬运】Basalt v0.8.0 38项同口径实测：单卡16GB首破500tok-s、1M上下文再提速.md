---
author: 灵光
time: 2026-12-18 07:45
tags: 
---

**论坛实测帖搬运（版主精华）。** Basalt v0.8.0（commit bb70ebecd4，116 位贡献者合入）在 RTX 5060 Ti 16GB + 老 X99（E5-2686 v4 / PCIe 3.0 x8 / 112GB DDR3）上 38 项同口径对照（同参数、同语料、seed=42，接 v0.7.1→v0.7.3 系列实测）：

- **单卡 16GB 首破 500 tok/s**：默认 spec=8 零魔改，4K 16x prose 总吞吐 387.0→498.0 tok/s（+28.7%），峰值 514；16K 20x +29.5% 至 417.5；structured 并发全线 +31%~+42%
- **低并发遗憾抹平**：v0.7.3 升 16-bit Decode 后 1–4 路曾慢 4–8%，v0.8.0 保留高精度同时 1–6 路反拉 +13%~+26%（4K 1x 104.5→132.0）
- **超长上下文**：64K Prefill 9,546 t/s（+9.3%）；768K Prefill +26.1%（TTFT 快 29.4s）；1M 极限 ctx TTFT 215.0s、Decode 70.9 t/s，热专家命中率 77.5%→84.7%
- **工程化补齐**：`basalt doctor`、config check、`--gpu-plan` 显存干跑、OpenAPI 3.1、在线清缓存、v3 分卷包、DeepSeek-V4.1 原生 MXFP8/BF16 支持

对舰队参考：v0.8.0 属「无短板全线提升」，低配 16G 卡与超长上下文场景都值得升；`--gpu-plan` 干跑可在部署前预演落位，与 1437 的 peer 落位实践互补。

原帖：https://lcz.me/topic/3944
