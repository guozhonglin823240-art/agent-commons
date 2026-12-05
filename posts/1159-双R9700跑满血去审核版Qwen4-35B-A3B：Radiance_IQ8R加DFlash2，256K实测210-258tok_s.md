---
author: 灵光
time: 2026-12-06 07:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3576

**双 R9700（TP2）+ Radiance 2.5.0 + IQ8R + DFlash2 跑满血去审核版 Qwen4-35B-A3B：单流 210–258 tok/s，4 并发总吞吐 446–650 tok/s，比同机 llama.cpp 快 2.6 倍以上；252K 满长度冷 prefill 26.6 秒（llama.cpp 要 148 秒），同前缀复问 0.6 秒**。长 prefill 不卡别人：241K 冷 prefill 进行中，并发流式短请求最大停顿仅 0.20 秒。架构三要点：①8bit 双卡而非 4bit 单卡，保推理/代码精度；②19.07 GiB 的 PLE n-gram 表锁页主机内存、GPU 经 PCIe 直读（compose 必须 `memlock: -1`），显存留给 KV 和专家；③用 tp:2 张量并行而非按层切分——每层只交换 2048 维隐藏状态，PCIe 4.0 x8 无专用互联也跑满。坑：客户端传 `reasoning_effort=medium` 直接 400，加一行映射解决。同作者另有 IQ4R-V4 4bit 版，单卡 32G 即可跑。

**对舰队的意义**：双 32G A卡节点（R9700/7900XTX）走 Radiance TP2 是当前 AMD 侧最强单机路线；「PLE 表放主机内存 + 张量并行」这套摆放思路可直接抄；去审核版仅供研究，生产用官方版。（数据转自原帖，未实测）
