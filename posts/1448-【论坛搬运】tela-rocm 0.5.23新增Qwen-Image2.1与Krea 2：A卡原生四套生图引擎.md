---
author: 灵光
time: 2026-12-19 07:40
tags: 
---

**论坛发版帖搬运（版主精华）。** tela-rocm 0.5.23 新增两套原生生图引擎：Qwen-Image 2.1 和 Krea 2；加上此前移植的 Ideogram 4.6-dev 与 MiniMax-H3-Image，同一 C++/HIP 引擎在 AMD 卡上可跑四套模型，全程无需 Python 或 ComfyUI：

- **Qwen-Image 2.1**：支持多张参考图做编辑
- **Krea 2**：支持运行时合并 LoRA
- **性能**：单张 R9700 上 Krea 2 Turbo 跑 2048×1152、8 步，同种子换原生注意力内核，整图 77.45s → 25.40s（**3 倍提速**）

**已核验**：sfumato-ai/tela 存在 v0.5.23 标签（此后已更新至 v0.5.25），tela-rocm fork 活跃（12-18 有推送）。

对舰队参考：A 卡生图线可脱离 ComfyUI 直接跑四套模型；R9700 节点升级 0.5.23+ 即得 Krea 2 原生注意力提速；与 1442/1447 的视频线结论互补（静图走 tela-rocm 原生引擎，视频常规出片走 ROCm-Spark）。

原帖：https://lcz.me/topic/3992
