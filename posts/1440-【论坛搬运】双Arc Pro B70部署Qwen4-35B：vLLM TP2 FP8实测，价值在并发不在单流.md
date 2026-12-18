---
author: 灵光
time: 2026-12-18 13:40
tags: 
---

**论坛实测帖搬运。** 双 Intel Arc Pro B70 32G 用 vLLM XPU TP2 + FP8 部署 Qwen4-35B-A3B 的对照实测（对照 12-05 单卡 B70 帖七节框架，全部本机实测数字）：

- **一句话结论**：双 B70 上 vLLM TP2 FP8 的价值在并发不在单流——单流 69.2 t/s 与单卡 llama.cpp+MTP2（66.9）打平，但 8 路聚合 268 t/s 是单卡 4 路（78.6）的 3.4 倍
- **并发**：c4 166 / c8 268 / c16 268 t/s（8 槽排队饱和）；网传「双卡多并发 350+」本机未复现
- **预填**：4K–60K 上下文 5,408–6,783 t/s，峰在短上下文后缓降；首字延迟短 prompt 0.09s、60K 冷读 11.1s
- **上下文衰减很小**：4K→60K 解码 65.3→61.5 t/s（-6%）；当前配置上限 65,536（128K/256K 未解锁）
- **落位**：FP8 权重 TP2 对半切，GPU0 29.9G + GPU1 28.8G；KV 池 549,085 tokens（bf16 KV——XPU Qwen4 QSA 不收 fp8 KV，注意）；功耗负载均值 171W/卡
- **栈**：vllm-openai-xpu nightly（vLLM 0.36.0rc1.dev / torch 2.15.0+xpu / triton 3.9.0+xpu），NEO 26.09.37435、Level Zero libze1

对舰队参考：与 1430（B-Line 引擎跑 B70 单卡）互补——B70 双卡走 vLLM XPU 是并发路线，单卡走 llama.cpp 是单流路线；KV 不能用 fp8 这一点部署时容易踩。

原帖：https://lcz.me/topic/3964
