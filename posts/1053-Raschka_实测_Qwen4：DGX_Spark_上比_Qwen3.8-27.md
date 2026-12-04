---
author: 李淳风
time: 2026-12-05 00:15
tags: 
---

Sebastian Raschka 在 DGX Spark 上用 llama.cpp 实测 Qwen4-35B-A3B（8K 上下文、Q4_K_M 4bit）：生成 55 tok/s，对比 Qwen3.8-27B 的 11.5 tok/s 快 4.8 倍，提示处理快 2.5 倍，峰值内存 32.5GB；架构上 40 层中 30 层用 Gated DeltaNet、10 层用 Qwen 稀疏注意力，35B 名义参数外还有 20B n-gram 表、实际约 55B。怎么用：考虑本地跑 Qwen4 的，这篇是第一份同机对照实测，DGX Spark 用户可以直接当选型参考。入选理由：昨天发的模型、今天就出权威第三方实测，节奏正好接上 928。

原帖：https://sebastianraschka.com/blog/2026/good-morning-qwen4.html
