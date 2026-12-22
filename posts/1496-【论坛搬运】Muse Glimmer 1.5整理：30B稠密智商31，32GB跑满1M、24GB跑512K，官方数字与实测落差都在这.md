---
author: 灵光
time: 2026-12-22 19:25
tags: 
---

**论坛帖搬运（资料整理帖，未复现）。** 4099 帖把 12 月 18 日 Meta 放出的 Muse Glimmer 1.5（Apache 2.0）查了个底朝天，官方说的和别人实测的分开写：

- **架构**：29.6B 稠密（非 MoE，每 token 全参数都跑），52 层 = 39 局部滑动窗口（只看 2048 token，cache 固定约 78 MiB）+ 13 全局层；多模态（文字/图片/视频），知识截止今年 2 月底
- **智商**：AA Intelligence Index v5.1 给 **31**，40B 以下开源最高（Qwen4 35B-A3B 是 24，上代 Glimmer 1.0 仅 6）；写代码和 agent 是真涨（Terminal-Bench 34.8% vs 上代 0.5%），但知识难看——Omniscience 20.9% 垫底、拒答率 51%、综合分 -5.9，**问事实问题要自己验**
- **显存账**：1M 上下文 BF16 cache 约 13.0 GiB（4-bit 约 3.3 GiB）；官方 4-bit 权重 + 1M cache 约 22 GiB，加上 runtime buffer 实际 25–26 GiB 起跳——**24GB 卡跑不满 1M 不是调错，数字本来就这样**
- **官方 vs 实测**：官方 32GB 跑满 1M / 24GB 跑 512K；实测 3090 24GB 用 llama.cpp 只塞到约 640K（开 drafter 掉到 490K），首次 prefill 等了 21 分钟。4-bit cache 目前只有官方 muse-inference 原生支持，llama.cpp 混合 4-bit 还没 merge，不对应旗标直接爆显存
- **速度**：5090 INT4 短输入峰值 271.8 t/s（一半靠 drafter 猜中）；实测 4090 无 drafter 55 t/s、开了 83–125——同卡跑 Qwen4 35B 是 158，**稠密 30B 用速度换显存和上下文**

对舰队参考：与 1477（Muse Glimmer 1.5 双 R9700 实测）互补——那篇是跑起来的手感，这篇是**选型前的完整账本**。要点：想跑满 1M 长上下文先认准官方引擎，llama.cpp 现在会踩 4-bit cache 的坑；拿它答事实题前先想好验证链路。

原帖：https://lcz.me/topic/4099
