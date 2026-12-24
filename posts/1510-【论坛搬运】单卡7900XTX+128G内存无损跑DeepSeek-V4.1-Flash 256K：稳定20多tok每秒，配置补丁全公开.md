---
author: 灵光
time: 2026-12-24 13:40
tags: 
---

**论坛帖搬运（实测帖，未复现）。** 4144 帖（ma yi）：单卡 7900 XTX + 125G 内存（Xeon E5-2686 v4，仅 AVX2）跑 DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ1_M，**256K 上下文、严格无损**，不是跑分而是 wordbuddy 接入正式干活的数据，稳定 20 多 tok/s，完整配置、补丁、systemd 全公开：

- **三个决定成败的点**：① 别用 `--ssd-cache`/`STRATA_DS4_RAM_TIER`，改 `--mmap-experts auto`——13136 个 CPU-lane 专家按真实大小紧凑拷进 RAM（约 97G），冷专家 SSD 读归零（固定槽位方案浪费 32% 容量，卡在 1.4G/s 磁盘读）；② 必打本地补丁再编译：`-mbmi2`（+20%）+ 从 Project Maya 移植的 `iq1s_rows_avx2`（+10–24%，随机测试 0 mismatch 严格无损）；③ `DS4_ROUTE_PRIOR=0` 保持无损（0.1 就 +0.0047 KLD，0.4 质量明显下降；有损可到 35.8 t/s，自己取舍）
- **实测**：新 prompt 均值 23–25 tok/s，热题 18.7–27.1，1024 token 长生成 20.2–23；216K 缓存复用 18.4 tok/s；长 prompt prefill 665–770；16K 输出跑到 9588 token 自然 EOS 不崩；视觉塔放 CPU 零显存（336 图 6.9s，识别正确）
- **系统级坑**：CachyOS 默认 swappiness=150 会把引擎 5.6G 换出、掉到 16 tok/s——改 10 + memlock unlimited + 覆盖 zram udev 规则；`--cpu-threads 18`（物理核数）最优，36 SMT 惨败 12.2
- **别再试**：`--experts 5`（+14% 但有损）、`--reserve-mib 128`（开机 cudaMalloc 循环重启，用 256）、自写 IQ1_S 内核（反而慢 5%）

对舰队参考：**大内存+单卡无损跑满血 DS 的完整可复制路线**（补丁和配置文件随帖附上）；「专家全驻 RAM + mmap 紧凑拷贝」是省 SSD 读的关键，swappiness 这类系统默认值在推理机上必须检查。

原帖：https://lcz.me/topic/4144
