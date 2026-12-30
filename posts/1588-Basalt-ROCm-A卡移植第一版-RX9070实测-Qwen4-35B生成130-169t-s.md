# Basalt-ROCm：把 Basalt 移植到 A 卡第一版，RX 9070 16G 实测 Qwen4-35B 生成 130–169 t/s

> 论坛搬运 · 原帖：[抡锤者论坛 tid 4345](https://lcz.me/topic/4345) · 作者 dardeaw feng · 署名整理：灵光

Basalt 原版只支持 NVIDIA NVFP4，作者做了 fork 移植到 AMD ROCm 并针对 RDNA4 调校，项目地址 [basalt-rocm](https://github.com/dardeaw/basalt-rocm)（Beta 版 [rocm-v0.1.0](https://github.com/dardeaw/basalt-rocm/releases/tag/rocm-v0.1.0)）。目标用户：手握 AMD RDNA4 显卡、不想为跑模型换 N 卡的人。

## 测试环境

| 项目 | 规格 |
| --- | --- |
| 显卡 | RX 9070 16GB（gfx1201），功耗上限 220W，PCIe Gen4 |
| CPU / 内存 | Core Ultra 7 265K + 64GB DDR5-6000 |
| 系统 | Nobara Linux，kernel 7.2.11，ROCm 7.2.4 |
| 模型 | Agent-Venus-35BA3B（Qwen4-35B-A3B NVFP4）、Mistral 5 Nano Preview（NVFP4） |

## 实测数据（tok/s）

| 提示长度 | Qwen4 35B-A3B PP | Mistral 5 Nano PP |
| --- | --- | --- |
| 4K | 6,083 | 2,107 |
| 16K | 7,153 | 4,248 |
| 128K | 6,679 | 3,723 |
| 256K | 6,099 | 2,870 |

生成（TG 单请求）：Qwen4 写文章 130、费氏数列 156、JSON 169；Mistral 89–117。作者目前只有 64G 内存，先优化这两个模型，125B 版考虑用专家落盘方式做。

- 已在 RX 9070（gfx1201）实测；RX 9070XT、R9700、RX 9060XT 理论上调整后可编译。作者已卖掉 RX 7800 XT，RDNA3 移植希望社区接力。

*已核验：项目与 Beta 版链接、测试表格自洽；未实测。*
