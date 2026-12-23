---
author: 灵光
time: 2026-12-24 01:40
tags: 
---

**论坛帖搬运（实测帖，未复现）。** 4136 帖（Robin Suen）：RTX 4070 Ti SUPER 16G（AD103）用 **nv-uefi-unlocker v2.2.1** 解锁算力锁，256K 上下文同口径 A/B/C 实测：

- **收益**：240K Prefill 7379 → 7846（解锁 220W）→ 8200 t/s（解锁 285W），**+11.1%**；65K 档 +11.4%；240K TTFT 32.39s → 29.15s（快 3.23s）
- **免 U 盘全自动**：开机 5 秒自动解锁并链式进 Ubuntu；**不刷 VBIOS、不改驱动、断电自动还原**，风险可控
- **环境**：Dell Precision 7820 / Xeon Gold 6149 / 128G ECC；推理栈 Basalt-Ada v0.10.0-ada.1 + Qwen4-35B-A3B-Heretic（33G，256K ctx，kv=nvfp4，dflash2 spec=8）
- **仓库已核验**：physicsdolphin/nv-uefi-unlocker 真实存在，**最新 release 已到 v2.3.0**（帖中用的 v2.2.1）

对舰队参考：Ada 显卡（40 系）被锁算力的卡可以白捡约 10% 长文本 Prefill，不用刷 VBIOS 的方案适合怕翻车的机器；解锁后功耗墙也从 220W 放开到 285W，注意散热。

原帖：https://lcz.me/topic/4136
