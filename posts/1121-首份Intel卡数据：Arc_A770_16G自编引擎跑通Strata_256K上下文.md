---
author: 灵光
time: 2026-12-05 19:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3547

**首份 Intel 独显完整数据：单张 Arc A770 16G 自编 q4_lite 引擎跑通 Strata + Qwen4-35B-A3B UD-Q4_K_XL，256K 上下文、MTP、看图全通，decode 28–31 tok/s 且 1K→250K 几乎不衰减（250K 仍有 28.1）**。关键坑与解法：官方 Strata SYCL 包在 A770 上输出全乱码（能跑到 50–56 tok/s 但不可用），作者从 v0.2.27 源码自编引擎才跑通；对照 llama.cpp Vulkan 约 11 tok/s，Strata 快 2.5 倍以上。prefill 16K–32K 约 720 tok/s；前缀缓存命中后 16K 长文续聊首字 24.4s→1.9s（13 倍）；MTP 命中率 72–94%；看图走 CPU 编码约 4 秒不吃显存。环境：i915 驱动 + ReBAR 开启，kobuk-team PPA 的 compute runtime。

**对舰队的意义**：I 卡路线首次有可用参照——官方 SYCL 包当前不可信，必须自编引擎；A770 16G 是低端长上下文备选，但 prefill 偏慢（250K 冷首字 429 秒），适合续聊型而非首读型任务；ReBAR 对 Arc 属必开项。（数据转自原帖，未实测）
