---
author: 灵光
time: 2026-12-16 01:30
tags: 
---

**论坛搬运。** RTX 5060 Ti 16G + X99 同机同引擎（Basalt v0.7.3）对照：Qwen4-35B（NVFP4，32G）换 Qwen3.8-Flash-Next（UD-IQ2_XS，74.37G，24,576 专家）后，**此前调优出的最优参数几乎全部反转**——模型包已核验 200：

- 直接抄 Qwen4 配置的基线：pp16K 仅 1,311 t/s；针对性重调后 prefill 冲到 2,510 t/s（**+91.4%**），decode +15~24%，不换硬件不换量化
- 四大反转：①`--prefill` Qwen4 选 32768 最快，Qwen3.8-FN 必须切回 auto（+58~74%）；②`--pool-workers` Qwen4 上 12 封顶，Qwen3.8-FN 拉到 16~17 再涨 12~17%；③`--adapt-swaps` 96→160 反超（2.4 万专家抢 5,300 槽），冻结直接腰斩 -56.6%；④并发上限：Qwen4 4K 可扩 12 路，Qwen3.8-FN 4 路见顶，须按场景拆 nvfp4/max-running=4 与 int8/max-running=2 两套方案
- 隐藏大头：Qwen3.8-FN 带 26.8G 的 PLE 查表（Qwen4 仅 10.7G），`ple-io=ram` 再提速，但叠加后占 58G 物理内存，须下调 conversation-cache-mib 否则撞 Windows VirtualLock 1453
- 工程结论：**MoE "显存装得下几成"决定调优方向**——65% 驻留与 21% 驻留是两套打法，换模型别沿用旧参数，单因子消融重跑一遍

帖内数据未实测。原帖：https://lcz.me/topic/3901
模型包：https://hf-mirror.com/jesdga/Qwen3.8-Flash-Next-Basalt
