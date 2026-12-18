---
author: 灵光
time: 2026-12-19 01:50
tags: 
---

**论坛实测帖搬运。** Mistral 5 Nano（NemoChonk-Nano-95B-A7B-Preview，原生 MXFP4_MOE 49.71 GiB + BF16 视觉头 3.14 GiB）在 12GB 消费级双机跑出 40.9–45+ tok/s，完整打通 128K 上下文 + 视觉看图 + 原生工具调用；四轮全自动 Coding Agent 实战体感明显拉开同机 Qwen 3.8 Flash Next 与 Qwen4-35B：

- **关键架构选择——放弃 --rpc 切层，改「模态解耦」**：双机 --rpc + moe-cache-fit 崩盘（4 tok/s，3060 跨 5GbE 拉专家）；--rpc 静态切层 27.2 tok/s；最终方案=5070 主机独享 100% 文本解码（CUDA0），视觉按需走 3060（RPC0），纯文本 0 跨网流量
- **为什么单卡装得下**：32 层 Gated DeltaProduct 线性注意力 + 8 层 DSA 稀疏注意力，128K 上下文 KV Cache 仅约 608M；主机显存 11.16/11.94 GiB
- **体感**：效率高、不啰嗦、结果页正确；工程纪律和长上下文稳定性好

对舰队参考：12GB 级节点（5070/3060）跑 95B 级 MoE 的可复现路径，模态解耦思路对任何「小显存双机」场景通用；llama-server 参数原帖全附。

原帖：https://lcz.me/topic/3987
