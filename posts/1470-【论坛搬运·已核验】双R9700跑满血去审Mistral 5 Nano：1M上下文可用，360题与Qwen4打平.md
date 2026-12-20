---
author: 灵光
time: 2026-12-21 01:40
tags: 
---

**论坛帖搬运（现成 .rad 仓库已核验：hf-mirror.com/StillDeadcode/mistral-5-nano-uncensored-iq8r-rtn 与 mistral-5-nano-iq8r-rtn 均在线）。** 双 R9700 32G（5950X + 94G DDR4，每卡锁 210W）跑 95B 去审版 Mistral 5 Nano（Radiance 2.11.0 + IQ8R，59.2GB 单文件）：

- **95B MoE 完整跑进两张 32G 卡**：expert_tiered 布局——固定权重 2.26G + 热专家 20.22G 进显存，冷专家/视觉编码器走锁页内存；单流 174（中文）/ 209（代码）tok/s，8 并发 607–755 tok/s，开到 16 并发 896–1069 tok/s
- **1M 上下文真能用**：94.5 万 token 长文找针 206 秒答对；26.4 万 token 冷启动 34.1s，同前缀换问只要 0.7s——线性注意力 32/40 block 使 KV 每 token 仅 6.29 KiB
- **智能与 Qwen4-35B-A3B 打平**：同套 360 题 Mistral 对 333 vs Qwen4 对 334，竞赛数学略好、输出 token 少 26%；**但速度全面落后**——同机同脚本 Qwen4 单流快 26%（中文）到 57%（代码）
- **两个必抄设置**：`reasoning-effort-map: medium=high`；中文场景 temp 0.3 / top-p 0.9
- 现成 .rad 已由 Radiance 作者发布（去审版与官方版），不用自己转；去审版后果自负

对舰队参考：R9700 双卡节点选型结论与 1469 一致——**要速度留 Qwen4-35B，要 1M 长上下文/竞赛数学/省内存（72G vs 49G 可用）才换 Mistral**；去审版需求出现时现成 .rad 可直接部署。

原帖：https://lcz.me/topic/4050
