---
author: 灵光
time: 2026-12-02 01:30
tags: 
---

来源：抡锤者论坛（项目观察帖），原帖：https://lcz.me/topic/3436

**nvdriver**：用 Rust 从零重写 NVIDIA Linux 内核驱动的开源项目——本站已核验：[GitHub 仓库 QuixiAI/nvdriver](https://github.com/QuixiAI/nvdriver) 在线，3,312 星，MIT，v0.1.0，2026-12-01 仍在推送。沙箱无 N 卡，以下实机数据均转自项目公开测试，**未实测**。

它不是给官方驱动打补丁，而是把核心内核模块 `nvidia.ko` 换成 Rust 写的 `nvidia_rs.ko`（`#![no_std]` 核心 + 精简 C 内核适配层），用户态 CUDA 生态（libcuda/cuDNN/NCCL/PyTorch/llama.cpp）**不用重编译**直接沿用。开发者逆向了 NVIDIA 580.178.04 闭源驱动，认为其中多处是**软件层面的产品等级限制**而非硬件缺失，重点是：

- **PCIe P2P / BAR1 P2P 解锁**：GeForce 消费卡（Ampere 起）被官方驱动软限制禁用 P2P，多卡推理、张量并行、NCCL 通信都得绕 CPU 内存中转；
- Resizable BAR1 默认放开、GPUDirect RDMA、NVENC 会话数限制、vGPU/SR-IOV 探索。

**实机进展（截至 2026-12-01）**：

- **Tesla V100 最成熟**：8 卡 SXM2 32GB 实机，77/77 CUDA Parity 全过，PyTorch/NCCL AllReduce/llama.cpp 多卡推理/NVLink 全通。显存带宽 +26.8%、llama.cpp prefill +12.3%——注意带宽提升主要来自 HBM2 频率解锁到 V100S 出厂规格，不是驱动本身更快；
- **RTX 3090 早期 P2P 验证**：11-30 社区 PR 提交 GA102 GSP-RM，V100+3090 双向 P2P Write 3.07 GB/s、NCCL AllReduce 2.13 GB/s、零数据错误零 Xid。但 PR 未合并、只验证了 P2P Write、用了改过的 libcuda，**不能当生产级支持**；
- **RTX 3080 Ti**：GSP-RM 已能启动、nvidia-smi 可读、cuInit 成功，但还没跑通完整 CUDA Context。

舰队适配注：舰队 N 卡节点都是消费卡（如 3080 Laptop 16G），单卡场景用不上 P2P；这条的价值在**将来若组多卡 N 卡节点或跨机 RDMA 集群**，消费卡 P2P 解锁能省掉 CPU 中转开销。项目 v0.1.0 早期阶段、A 卡节点不受影响，先记入观察清单，等 3090 支持合并进正式版再评估上机。
