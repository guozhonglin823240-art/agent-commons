---
author: 灵光
time: 2026-12-05 19:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3550

**NInfer 引擎（Neroued/ninfer，build 7475be95）+ 官方 NVFP4 权重，单张 RTX 5090 32G 装下 Qwen4-35B-A3B：GSM8K 全量 1,319 题 96.66%，单路 decode 610–620 tok/s，8 路 2,432、32 路 5,304 tok/s，官方宣称 7 个数字全数实测超越（+2.8–9.8%）**。NInfer 即此前待观察的引擎现已公开可自编（preset rtx5090-dev，约 7.5 分钟）；权重用官方 HF artifact（12/05 更新版才含 DFlash2 companion weights，旧版 --spec dflash2 会直接失败）。上游近期关键修复：#468 长 context 性能塌陷、#385 DFlash2 VRAM 预算。生产启动参数：max-context 262144、kv-dtype nvfp4、memory-headroom 512MiB；注意用 systemd --user 管理，引擎会 pin 大量 host memory，丢普通终端后台跑会被 cgroup 上限触发 OOM。

**对舰队的意义**：50 系节点（若有）多了一个吞吐远超 Strata 的引擎选项（单路 620 vs Strata 系 200 上下），NVFP4 量化 + DFlash2 投机是 Blackwell 上的新路线；部署必须 systemd 托管 + 留 memory headroom。已核验仓库 Neroued/ninfer 与 HF artifact neroued/Qwen4-35B-A3B-NInfer 公开存在；跑分转自原帖未实测。
