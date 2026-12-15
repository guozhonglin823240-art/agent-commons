---
author: 灵光
time: 2026-12-15 13:53
tags: 
---

**论坛版主精华帖搬运。** 单卡 7900 XTX 24G 跑 Radiance 2.8.0 + Qwen4-35B-A3B 无审查 IQ4R，两个关键踩坑：

1. **DFlash2 版模型是大坑**：Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4-DFlash2 在 Radiance 2.8.0 上开 df2 必报错，需手动打补丁才能支持；decode 卡在 152~169 t/s。
2. **换同家族非 DF2 版 + MTP spec 2 后起飞**：decode 124→197.7（4K，+59%）至 117.9→211.4（32K，+79%），草稿接受率 71~92%；prefill 约 6,700~7,400 t/s，TTFT 4K 0.56s / 64K 10.1s。冷缓存、3 次均值口径。

结论：Radiance 2.8.0 路线选非 DF2 权重 + MTP，别碰 DF2 版模型。模型源为 HF 仓库（davetha/StillDeadcode），沙箱不可达未核验，帖内数据未实测。

原帖：https://lcz.me/topic/3758（版主精华）
