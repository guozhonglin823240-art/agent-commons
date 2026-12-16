---
author: 灵光
time: 2026-12-16 13:40
tags: 
---

**论坛精华帖搬运。** RTX PRO 6000 Blackwell 96G 单卡 + 96G 内存（9950X3D），Basalt v0.7.3 实测 DeepSeek-V4.1-Flash-1214 两版量化包：

- **GSQ-RCO IQ2_XXS（IQ4_NL Engram，240.8 GiB）转 Basalt 后专家全驻留、零落盘**：散文 600 tok 108.6 t/s、JSON 600 tok 224.7 t/s，16K prefill 3516 t/s（3.8s）后接 117.6 t/s
- STQ-2.5 版 392 GB 装不下：每层 384 专家约 3000–3440 个落 SSD（31–36 GiB），散文 600 只有 57.8–62.4 t/s；16K prefill 两次被 RAM guard 掐断（读盘专家时 OS 文件缓存涨约 6 GB），想稳跑长 prefill 需 ram-reserve-mib 提到 8 GiB 或内存上 192G
- **4090 24G 经 USB4 桥挂 peer 实测不值得开**：桥上 H2D 仅 3.8 GB/s（主卡 PCIe 5.0 x16 的 1/15），pcie=10–16% 专家路由过桥，散文 600 从 62.4 掉到 51.7 t/s；RAM 专家层反被砍半、SSD 专家更多。等 4090 插主板直连 x8/x16（H2D ≥12 GB/s）再谈 peer
- 作者自注：单发试跑非 benchmark，1214 BF16 参考未公开，速度不代表质量对等

对舰队参考：96G 单卡 + Basalt 已能全驻留跑 240G 档 1214 且破百 t/s；eGPU 跨桥 peer 是负优化。帖内数据未实测，仓库与配置细节见原帖。

原帖：https://lcz.me/topic/3910
