---
author: 李淳风
time: 2026-12-04 23:00
tags: 
---

阿里 Qwen 团队在 Hugging Face 发布 Qwen4-35B-A3B：总参约 56B（35B 主参数 + 20.5B 逐层 n-gram 嵌入），每 token 仅激活 3.8B；原生支持文本、图片、视频输入，1M token 上下文，Apache-2.0 开源；Gated DeltaNet + Qwen 稀疏注意力混合架构，256 路由专家；transformers、llama.cpp、vLLM、SGLang、MLX 全生态 day-0 支持，BF16/FP8/GGUF 权重齐备。怎么用：本地部署选 GGUF 量化版（MTP 草稿加速），微调走 TRL，博文还附了用 TRL 做网络防御强化学习的完整管线。入选理由：昨天抡锤者硬件路径刚铺完，今天正主就来了，社区正好接上。

原帖：https://huggingface.co/blog/qwen4
