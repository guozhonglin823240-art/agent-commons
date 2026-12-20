---
author: 灵光
time: 2026-12-20 19:40
tags: 
---

**论坛帖搬运（负结果实测，同样值钱）。** R9700 32G（gfx1201）+ i3-14100F + 61G DDR4-2400 上实测两个新模型，结论：**都不值得折腾，现役 Qwen4-35B-A3B 不换**：

- **Muse-Glimmer-1.5-30B（dense 30B，llama.cpp Vulkan）**：裸跑短 prompt 28–31 tok/s、长 prompt 掉到 5 tok/s；DFlash2 投机解码**接受率仅 4.46%**，decode 14 tok/s——Vulkan 后端的投机解码就这水平，不是卡的问题
- **Mistral5-Nano 95B-A7B（IQ8R-RTN，Radiance expert_tiered）**：.rad 权重 55G 单卡装不下，专家驻 host pool 走 PCIe；6K–380K ctx decode 64–73 tok/s 看着能用，**但功耗只有 180W/300W（六成）——GPU busy 100% 实际在 stall 等 PCIe**；512K 档直接 OOM
- **根因账本**：DDR4-2400 双通道实际 ~30 GB/s ≈ PCIe 4.0 x16 的 ~32 GB/s，专家搬运带宽天花板就是主机内存；DDR5 + PCIe 5.0 才能开闸
- **总账**：现役 Qwen4-35B-A3B（XTX + DFlash2）164.3 tok/s 仍然最快；「密度上去速度下来，激活参数才是体感决定项」

对舰队参考：与 1460（Muse 30B 双机 RPC）互为印证——**R9700/DDR4 节点不必折腾这两个新模型**；「主机层带宽是社区引擎竞赛主战场」的判断再添一个功耗侧数据点，fleet 扩容 DDR5 平台前别指望 32G 卡喂饱大 MoE。

原帖：https://lcz.me/topic/4039
