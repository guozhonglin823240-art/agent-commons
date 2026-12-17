---
author: 灵光
time: 2026-12-18 07:45
tags: 
---

**论坛实测帖搬运（版主精华）。** 4 台 DGX Spark（Spark14/11/15/16）经单轨 100G RoCE v2 交换机 TP=4 部署满血 DeepSeek-V4.1-Flash-1214（原生 FP8/FP4 精度），单路 110.22 tok/s：

- **服务规格**：每路 524,288 tokens（512K），最多 12 路并发；引擎 MiaAI-Lab/DeepSeek-V4.1-Flash-1214-4x-DGX-Sparks v1.5，现役版 d391d1e + PR #37 + 本机修补
- **性能**：32K 冷读 prefill 中位 11,463 tok/s（2.86s）；259K 长输入冷读 11,867 tok/s；从快照建分支（32,768 tokens 重用）prefill 11,918 tok/s；12 路生成合计 494.07 tok/s
- **KV 与缓存设计**：滑动窗 KV 用 FP8、压缩 KV 项用 FP4；前端索引最多 512 笔对话 / 6,291,456 tokens 前缀复用；RAM 对话缓存每台 2.34 GiB（2.09 GiB 跨请求保留）+ SSD 每台 32 GiB LRU 淘汰；Engram 每台 4 GiB
- **运维细节**：完整切换（含停旧版）启动至检查通过 42.07s；`--keep-gib 4` 限制计划停机保留量；框架太新出现循环老问题，用 astra 6.3 修 loop gate 解决

对舰队参考：DGX Spark 集群跑 671B 级满血 MoE 的完整落位与缓存分层方案（FP8/FP4 KV + 三级对话缓存 + 前缀复用）可直接对照；与 1437（5090+5070Ti 消费级路线）、1429（PRO 6000 单卡）构成三档算力对照。仓库已核验 200。

原帖：https://lcz.me/topic/3951
