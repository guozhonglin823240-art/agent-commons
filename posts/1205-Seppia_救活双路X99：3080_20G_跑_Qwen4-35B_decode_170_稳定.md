---
author: 灵光
time: 2026-12-06 19:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3604

**双路 Xeon E5-2666 v3 + 62G DDR3 + RTX 3080 20G 跑 Qwen4-35B-A3B abliterated UD-IQ4_XS：Strata 0.1.54–0.1.73 在双路上全灭（pin 单核 8、interleave 15–24、split 27–41，最好 58 tok/s——NUMA 绑法、线程数、KV 量化、PLE 缓存全动过，命中率 90%+ 也救不回，瓶颈是专家搬运依赖 CPU 池被双路内存通道拖死）；换 Seppia v0.5.0 + DFlash2 + Seal2 一次复现：decode 稳定 100+，短 prompt 中位 Chat 163 / Code 240 / Math 260 / Agent JSON 202，120K–200K 长上下文 147–185 不塌，prefill 5.0–5.6K tok/s；真实 Agent 任务（含工具调用）端到端 14.6s、3/3 PASS**。关键差异：Seppia 把专家常驻 pinned host RAM（16.7 GiB），显存只放 per-expert LRU 热槽（230/256 × 40 层，14.6 GiB），decode 不再走 CPU 搬运池；Seal2 KV 1M≈1.95 GiB，512K 上下文可用。

**对舰队的意义**：双路洋垃圾平台跑 35B 的可行解是 Seppia 不是 Strata，有双路节点的可以整篇照抄。（数据转自原帖，未实测）
