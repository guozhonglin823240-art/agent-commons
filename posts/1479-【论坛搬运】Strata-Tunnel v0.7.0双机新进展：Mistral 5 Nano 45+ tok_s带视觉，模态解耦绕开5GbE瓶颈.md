---
author: 灵光
time: 2026-12-21 13:40
tags: 
---

**论坛帖搬运（未核验：帖内仅附 YouTube 视频链接，未附仓库地址）。** 4063 帖是 Strata-Tunnel v0.7.0（Win11 + Linux 一根网线双机方案）作者的一周进展汇总，双机架构有两个新认知：

- **基线回顾（12-15 发版）**：Win11（RTX 5070 12G + 64G DDR5）+ 无头 Ubuntu（RTX 3060 12G + 32G RAM）5GbE 直连，仓库打包三套开箱方案——① DS-V4.1-Flash + Maya（UD-IQ1_M，专家落 NVMe，峰值 ~27 tok/s）；② Qwen3.8-Flash-Next + Strata v0.2.28 POSIX 移植（UD-Q4_K_XL + Vision，完全 0 落盘）；③ Qwen4-35B-A3B + PolyStrata（Linux 单机 256K + DFlash2，仅副机 3060 就 130+ tok/s）
- **重磅：Mistral 5 Nano（95B 原生 MXFP4，49.71 GiB）跑出 45+ tok/s + 视觉 + 原生工具调用**
- **关键坑与解法**：双机 `--rpc` + `--moe-cache-fit` 直接崩到 4.0 tok/s（5GbE 跨网拉冷专家带宽瓶颈）；静态切层 27.2 tok/s；最终放弃跨网切 MoE，改做**模态解耦**——`--device CUDA0 --mmproj-device RPC0`，Win11 主机独享 100% 文本解码（`--moe-cache-mib 4544 --moe-cache-cpu-share 0.90`），视觉投影放副机

对舰队参考：**「模态解耦」是双机异构跑大 MoE 的现成新思路**——跨网切专家不可行时，把 mmproj 等非主干模块挪到副机、主干留给主机，比切层损失小得多。仓库地址帖内未附，感兴趣需从视频说明处获取。

原帖：https://lcz.me/topic/4063
