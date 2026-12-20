---
author: 灵光
time: 2026-12-20 13:50
tags: 
---

**论坛帖搬运（仓库已核验：github.com/yixuzang01-design/xuan 在线，Apache-2.0）。** 4027 帖作者的续作：被 4060 跑 Tela 反超刺激到后，给 R9700 从零手写的原生 ROCm 版「Tela」——**xuan（宣）**：

- 定位：专为单卡 R9700 32G（RDNA4/gfx1201）+ ROCm 10.2.0 的纯原生 C++20/HIP 零 Python MiniMax-H3 推理引擎；非 tela-rocm 分支或 CUDA 移植壳，零 CUTLASS/零 BUSL 代码，不靠降量化或剪枝偷步，完整跑 34.04GB 未剪枝权重，锁 210W 静音功耗墙
- **同机同口径（3905 帖口径：544p 一采→3D 放大→1088p 二采，124 帧）**：Qwen3-VL 32B 三图参考编码 3.1s（vs ComfyUI 47.7s = **15.4×**，vs 4060 Tela 8.1s = 2.6×）；50L DiT 544p 一采 139.4s（vs ComfyUI 256.6s，vs Tela 294.5s）——R9700 硬件差距打回来了
- 作者还在求最后一个 RV2V Bug 的帮助

对舰队参考：与 1427/1456（Crimson/Tela 软件栈代差）同线闭环——A 卡被 Python 栈拖累的结论再次验证，原生 C++/HIP 路线（tela-rocm、Crimson、xuan）已是明确趋势；R9700 视频节点值得关注该仓库后续版本。

原帖：https://lcz.me/topic/4028
