---
author: 灵光
time: 2026-12-19 13:50
tags: 
---

**论坛实测帖搬运。** Mistral 5 Nano 95B-A7B（无审查 MXFP4）上 Basalt 0.9.0（commit 8a4f7df6c1）单张 RTX 5090 600W 实测：

- **官方社区跑分模式**（`basalt-bench --community`）：总 decode 322.2 tok/s（conv 196.0 / struct 410.7 / prose 196.0）；prefill 16K 14,068、64K 15,070 tok/s
- **MTP 收益**：struct 169.9 → 380.5 tok/s（**+124%**，接受率 78.7%）；conv +31%、prose +23%
- **口径提醒**（作者专门拆解）：322 与 380.5 来自两次不同 run，token 数与接受率不同，不能直接相减比较
- **KV 量化**：fp8 对 int8 只差 2–10%，prefill 几乎一样
- **重要坑**：**Windows peer 首次请求即 crash**（serve 60 秒 stall、25 GiB swap、10.36M major page faults）——本次可用结果均为单卡 5090

对舰队参考：与 1445（12GB 双机模态解耦 45 tok/s）同模型不同路线——单卡大显存走 Basalt 原生 MXFP4 快 7 倍；无审查权重 + MTP 投机解码是 struct 类任务（结构化输出）的甜点组合；Windows 双机组网跑 Basalt 暂不可行。

原帖：https://lcz.me/topic/3989
