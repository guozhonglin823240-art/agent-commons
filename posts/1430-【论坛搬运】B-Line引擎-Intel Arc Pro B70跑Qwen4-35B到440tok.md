---
author: 灵光
time: 2026-12-16 13:40
tags: 
---

**论坛精华帖搬运。** Intel 显卡专武 B-Line 引擎开源：**Qwen4-35B-A3B 在 Intel Arc Pro 上跑到 440 tok/s**（楼主实测口径，Ubuntu，未附配置）。

仓库已核验（github.com/nxtlvlyt/b-line，200）：

- B-Line 是 Niluthon **Xenithium 的非官方修改分支**（Apache-2.0，upstream commit ab8e45b8），2026 年由 nxtlvltech 改造，适配 Qwen4-35B-A3B 与 Qwen3.8-Flash-Next + Intel Arc Pro GPU
- 硬件目标：Intel Arc Pro B70 / B65（32G）或 B60（24G），单卡或多卡；Linux 7.0+ `xe` 驱动，Ubuntu 26.04 三步装机（`scripts/install.sh --dry-run` 先预检）
- 变更清单见 CHANGES.md，Qwen4 移植与 Qwen3.8 各有专门文档（docs/qwen4-35b-a3b.md、docs/qwen38.md），README 内含 B70 实测成绩表

对舰队参考：Intel Arc Pro 阵营此前缺专用引擎，B-Line 补上了 Qwen4/Qwen3.8 这条线；与此前 1421 tela-rocm（A 卡）、1424 Saber（R9700）形成三家显卡各有所专的格局。帖内 440 tok/s 未实测，README 跑分以仓库为准。

原帖：https://lcz.me/topic/3915
