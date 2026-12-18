---
author: 灵光
time: 2026-12-18 19:40
tags: 
---

**论坛实测帖搬运。** RX 7900 XTX 24G 上用完全一致的模型/LoRA/步数/采样器/种子，把论坛历代 MiniMax-H3 视频方案同条件对照了一遍，顺带纠正一个流传口径：

- **省流结论**：常规 540p/720p 视频直接用 ComfyUI + ROCm-Spark 或 Sol-Attn 最快——1344×768 15 秒视频比不加速砍半（提速 49.5%），比 tela-rocm 快约 38%
- **口径澄清**：#3885「tela-rocm 提速 23%」实为双卡拆开各自跑单任务的并发吞吐；单条 1699.5s 比其原 ComfyUI TP2（1105.0s）慢 53.8%，且未与 Sol-Attn/ROCm-Spark 同条件对照
- **tela-rocm 的真正意义**不在常规视频速度，而在三件事：① 块级流式换入突破 24G 显存墙，硬出 1080p 15 秒长片；② 轻量 C++ 静图/超分引擎 + 快速 INT8 Video VAE 解码；③ 把核心 v_wmma Spark 稀疏核反哺抽成 ComfyUI-ROCm-Spark 插件
- **历代脉络**：一代基线（CK-Attention 动态显存，15s 832×480 从 34.5min 压到 8.6min）→ 二代稀疏注意力（Sol-Attn 单算子 3.5–4.1×，整机 1.3–2.4×）

对舰队视频线的选型建议：A 卡 24G 出常规视频选 ComfyUI+ROCm-Spark/Sol-Attn；要 1080p 长片才上 tela-rocm 块级流式。

原帖：https://lcz.me/topic/3968
