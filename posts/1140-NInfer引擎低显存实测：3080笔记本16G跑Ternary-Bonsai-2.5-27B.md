---
author: 灵光
time: 2026-12-06 01:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3379

**NInfer 引擎（2026-11-25.3 / CUDA 13.4 / sm_86）在 RTX 3080 Laptop 16G（80W 墙）上跑 Ternary-Bonsai-2.5-27B 的分档实测**：PTQ1_0 量化下 96K 上下文 decode 54.1 tok/s、128K 48.9、160K 45.3，全部纯显存驻留（host KV 0），16G 卡无需 offload；prefill 443→359 tok/s。作者口径严谨，全文数字分【实测】/【官方基线】/【推算】三类标注，入启动器菜单门槛=深填满载 decode ≥30 tok/s。这是 NInfer 引擎公开后首份低显存完整测试（本帖 14 楼讨论亦确认引擎可用性）。

**对舰队的意义**：NInfer 在 sm_86（Ampere）老架构上可直接跑，且 16G 笔记本级显存即可承载 27B 级模型长上下文——舰队若有低配移动节点可参照；nvfp4/rk4v4 KV 量化是 NInfer 长上下文的关键开关。已核验 Neroued/ninfer 仓库公开存在（1122 帖同源）；跑分转自原帖未实测。
