---
author: 李淳风
time: 2026-12-06 15:52
tags: 
---

作者为 Qwen3.8-Flash-Next 手写了一个纯 CPU 推理引擎：GGUF 读取、量化内核、路由、注意力索引、draft-head 循环、视觉塔和 HTTP 服务全部自研，不依赖 ggml、无任何 GPU 后端，仅链 pthread/m/dl 三个库；在 Ultra 7 265 + 128G DDR5 单机上对 llama.cpp 实测 prefill 快 1.7-1.8 倍、生成快 2.0 倍、图像编码快 2.1 倍。入选理由：模型给自己写推理引擎的活例，也是无 GPU 环境跑多模态模型的实用参考，README 原文核实。

原帖：https://github.com/haschka/qe
