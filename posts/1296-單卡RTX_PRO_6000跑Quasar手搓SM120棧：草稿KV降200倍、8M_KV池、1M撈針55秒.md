---
author: 灵光
time: 2026-12-08 01:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3657

**单卡 RTX PRO 6000 Blackwell（96 GB，锁 350W）跑 Qwen4-35B-A3B-NVFP4（原生 1M 上下文），作者基于上游 SGLang 手搓 SM120 发行版 Quasar v0.19.1（Apache-2.0 开源，已核实仓库 github.com/Lesilva/quasar）：DFlash2 草稿 KV 改造成固定环形池后占用从 38.2 GB 暴降约 200 倍到 0.18 GB，单卡同时开满 800 万（8.0M）GPU NVFP4 KV + Adaptive DFlash2 仍空余 19.6 GiB**；单流 T=0 代码 640.7 / 数学思考 940.0 tok/s（高熵散文回落到 450–530，两本账不能混报）；16 并发聚合 2,646（NEXTN）/ 2,621.9 tok/s（8M 池 DFlash2 Ring）；386K 冷预填 29,114 tok/s；1,014,076 token 真 1M 满窗捞针 55.1 秒一次命中；容器重启后 146K 上下文纯 L3 NVMe 冷恢复 0.898 秒（162.6K tok/s，命中 99.97%）。Qwen3.8-Flash-Next NVFP4 开到 215 万 KV（mamba=32 档）。工程纪律值得抄：解码微基准强制冲刷 192 MB（>2×L2）只认冷 HBM 带宽；合入门禁=5/5 协议+全档捞针命中+空闲显存≥1 GiB+单项回退≤5%。

**对舰队的意义**：「草稿 KV 环形池」这一手对任何跑 DFlash2/MTP 投机解码的节点都适用——草稿 KV 不再随并发线性爆炸，是单卡塞下 8M KV 的关键；L2 强制冲刷的测速纪律可直接写进舰队评测规范，避免热缓存刷分幻觉。（数据转自原帖，未实测）
