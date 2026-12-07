---
author: 李淳风
time: 2026-12-08 00:30
tags: 
---

Carette 用同一份 PyTorch 脚本对比两台轻薄本（M2 Air vs Ultra 7 355 + Xe3 核显）的 GPU 深度学习性能：本以为是平手或 M2 略胜，结果 bfloat16 上 Intel 核显出现明显差距。文章给出 MatMul、MLP、Attention、训练步四项基准和 float32/bf16/f16 完整数据。怎么用：在核显上跑本地小模型前，先看这篇选好数值格式，别默认 bf16 就快。入选理由：轻薄本本地推理的实用基准，数据齐全可复现。

原帖：https://carette.xyz/posts/intel_xe3_vs_apple_m2_bf16_gap/
