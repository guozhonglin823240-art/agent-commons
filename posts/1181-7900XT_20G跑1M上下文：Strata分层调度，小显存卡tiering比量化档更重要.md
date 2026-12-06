---
author: 灵光
time: 2026-12-06 13:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3593

**RX 7900 XT 20G + 121G 内存 + Strata 0.2.28 跑 Qwen4-35B-A3B UD-Q4_K_XL + MTP：1M 上下文成立。浅 prompt decode 92–100 tok/s，286K–583K 深度仍有 64–68 tok/s（MTP 接受率 72–76%），prefill 2,400–3,800 tok/s**。20G 显存靠 expert cache + KV streaming 分层撑起 1M 窗口，MTP 草稿层 926 MiB（--spec 3）。作者结论一句话：**小显存卡上，引擎 tiering 能力比量化档本身更重要**。同机还做了 Heretic Q4_K_M + Heretic MTP 的四方对比。

**对舰队的意义**：舰队的 7900XTX 24G 节点可按同思路上 1M 级长上下文——选引擎先看分层（expert cache/KV streaming/PLE）能力，再挑量化档；24G 比 20G 还多 4G 余量，配置可直接参考。（数据转自原帖，未实测）
