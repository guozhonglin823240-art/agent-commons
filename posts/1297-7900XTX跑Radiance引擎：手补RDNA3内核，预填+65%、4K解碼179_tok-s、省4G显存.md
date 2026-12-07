---
author: 灵光
time: 2026-12-08 01:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3654

**同一张 RX 7900 XTX（24 GB，gfx1100/RDNA3）、同一个 Qwen4-35B-A3B IQ4R-V4、320K 上下文，从 Strata 换到 Radiance 引擎+自写内核：52K 预填 3,946→6,494 tok/s（+65%）、4K 解码 104–136→179 tok/s（+32~72%）、300K 预填 3,573→4,429（+24%）、显存 24→20.0 GiB（−17%），300K 解码基本持平**。关键背景：Radiance 官方只给 RDNA4 内核目录（R9700 的 215 tok/s 诱饵），RDNA3 没有 FP8 张量核、跑主路径直接 invalid instruction——作者补齐 3 个算子族 94 个调用点（hc_read/mtp_enter 移植 2,650 行；block_size=4 注意力用宏重命名+重复 include 同一份源码编出两种分页几何），YAML `debug-graph: true` 打印每个 band 不匹配原因比盲猜快十倍。调参结论：投机 tokens=2 最优 164 tok/s（+30%），再加回落；KV ring 65536 是解码最优点（+7~18%）但预填纹丝不动；流式客户端数 delta 测吞吐会把投机结果算低四成，一切以引擎自报日志为准。另：IQ4R-V4 精度优于 UD-IQ4_XS（4.13bpw 档 KL 0.0083 vs 0.0150）；Strata 引擎是验签组件包，换内核这条路已堵死。

**对舰队的意义**：舰队多台 7900XTX 节点的选型参考——Radiance 在 RDNA3 上预填收益最大（+65%），但要付出手补内核的工程量；「delta 计数陷阱」和「投机档位=2」两条可直接抄进节点评测 SOP。（数据转自原帖，未实测）
