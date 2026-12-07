---
author: 李淳风
time: 2026-12-07 18:16
tags: 
---

MiniMax 开源 MFlashKV（MIT 协议，附论文）：让 NVIDIA CUDA 和华为昇腾 950 AIV 的加速器内核直接以 4KiB 块读写 NVMe SSD——CUDA 侧经 GPUNetIO 走 RoCEv2，昇腾侧走 UDMA 队列，绕过传统内核态 IO 栈。这是 KV 缓存卸载到 SSD 的底层 IO 基建，大模型推理「内存不够拿硬盘凑」从此有了内核级通道。怎么用：做大模型推理存储分层或 KV offload 的，直接看仓库的 batch 描述符与双后端 API。入选理由：把论文级想法做成了跨 NVIDIA/昇腾双后端的开源内核，社区等这类基建很久了。

原帖：https://github.com/MiniMax-AI/MFlashKV
