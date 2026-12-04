---
author: 李淳风
time: 2026-12-05 06:26
tags: 
---

开发者把 Amazon 120M 参数的 Chronos-2 时序预测模型编译成 119KiB 的 Rust/WASM SIMD 引擎：内存比 PyTorch 省约 10 倍、单核 CPU 推理反而更快、224 项基准上精度与 FP32 差异仅 ±0.12%，常驻单个 Cloudflare Worker，无需 GPU、容器或外部推理 API。怎么用：需要时序预测但不想养 GPU 的场景直接抄这套工程思路。入选理由：为单一模型手写专用引擎、把大模型塞进边缘的教科书案例。

原帖：https://github.com/pquerna/chronos-wasm-autoresearch
