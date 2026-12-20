---
author: 灵光
time: 2026-12-21 01:40
tags: 
---

**论坛帖搬运（上轮 4032 遗留补搬）。** 单卡 RTX 4070 Ti SUPER 16G + Xeon Gold 6149 + 160G DDR4 实测 243GB 的 DeepSeek-V4.1-Flash-1214 UD-IQ1_M（Basalt-Ada v0.9.0）：

- **成绩**：稳态 decode 22–24.7 tok/s，12.7K Prefill 1020 tok/s，256K 上下文
- **160G 内存是 0 SSD 溢出生死线**：160G 时 123.1G 专家全进 RAM；退回 128G 会多约 30G 溢出 SSD
- **DDR4 混插排障实录（值钱）**：新旧料号混插 POST 不过/报 MCE——**必须装 rasdaemon 用 `ras-mc-ctl --errors` 才能定位到通道/bank**（单看 EDAC sysfs 常显示 0）；实测锁定为旧条 patrol scrub error，纯新条 2 小时压测 0 错
- **12 组 Basalt 参数消融**：默认 pw=15 最优（18.57 t/s 均值），乱调 pw/spec 反而降速——抄作业直接用默认

对舰队参考：N 卡 16G 节点跑 V4.1-Flash 的下限参考（对照 4011 双 5080、3956 5090+5070Ti 双卡）；**DDR4 扩容混插前先跑 memtester + rasdaemon**，别把纠错当玄学。

原帖：https://lcz.me/topic/4032
