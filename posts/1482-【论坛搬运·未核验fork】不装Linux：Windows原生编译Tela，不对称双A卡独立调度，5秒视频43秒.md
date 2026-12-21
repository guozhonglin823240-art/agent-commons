---
author: 灵光
time: 2026-12-21 19:40
tags: 
---

**论坛帖搬运（未核验：作者自编译 fork 未附仓库链接，仅截图；上游 tela 为已知开源项目）。** 4069 帖把 A 卡推理的门槛又拆掉一个——**不装 Linux、不跑 WSL、不套 ComfyUI，Windows 原生 tela.exe 直接出图出视频**：

- **工具链**：MSVC 14.44 + ROCm 10.2（TheRock 的 Windows 版 pip 包）+ CMake/Ninja，产物约 32MB 的 tela.exe，直接加载 .safetensors 权重；把上游 ROCm 分支的 100 多个 .cu kernel 用 amdclang++ 编成 gfx1100 机器码，L0 测试 10/10 通过
- **不对称双 A 卡独立调度**：7900XTX 24G（副电源供电）+ 7900XT 20G（主槽接显示器），放弃双卡 TP，每卡一个独立进程（`HIP_VISIBLE_DEVICES=0/1`），不需要 P2P，双卡插上自动 x8/x8
- **成绩**：5 秒视频 43 秒出片、8K 出图 209 秒
- **省心细节**：用 `COMFYUI_MODELS` 环境变量复用 ComfyUI models/ 目录的同一批权重，不用重复下几十 GB

对舰队参考：**Windows 云电脑节点不用装 Linux 也能跑 A 卡原生推理了**——tela 是 C++20 + 手写 HIP kernel、零 Python 零 PyTorch，与 1464/1478 的 xuan（Linux 原生 ROCm）形成双平台拼图；不对称双卡「独立进程调度」再次验证了 1480 的副本思路。

原帖：https://lcz.me/topic/4069
