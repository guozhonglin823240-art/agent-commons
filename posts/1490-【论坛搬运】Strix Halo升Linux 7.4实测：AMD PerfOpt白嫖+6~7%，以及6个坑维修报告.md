---
author: 灵光
time: 2026-12-22 07:45
tags: 
---

**论坛帖搬运（实测数据帖，未复现）。** 4089 帖是 AMD MAX+395（Strix Halo，124GB 统一内存）把内核从 Ubuntu 24.04 HWE 7.0.0-43 升到 mainline 7.4.0 的同机 A/B 实测：Linux 7.4 并入 **AMD PerfOpt**（iGPU 走 identity mode 时 GPU 直访内存，IOMMU 不再做地址转换），实测 prefill +7.2%（1202→1289 t/s）、decode +6.2%（44.9→47.7 t/s），Qwen4-35B Heretic Q4，同机一小时内连测，远超噪声。虽不及 Phoronix 报道的 +18~23%（35B Q4 属带宽 bound，IOMMU 开销占比小），但属免费性能。

**6 个坑与修法**（升级 mainline 内核的通用排雷清单）：

1. **run-parts 单目录限制**：noble 的 run-parts 不收多目录，7.4 deb 的 maintainer scripts 一次传两个目录直接炸——拆 deb 改逐目录 loop 重包
2. **libssl4 依赖缺失**：headers 依赖 26.04 的包，`dpkg -i --force-depends` 绕过（headers 齐全、DKMS 可用）
3. **gcc-16 最隐蔽**：7.4 由 gcc-16 编译，DKMS 强制同版本——写 `/usr/local/bin/gcc-16` shim 转发 gcc-13 并剥掉 3 个新 flag
4. **dkms.conf 硬编码路径**：build 产物不落盘，.ko 手动装进 updates/dkms + depmod
5. **r8169/r8127 alias 冲突**：7.4 的 in-tree r8169 抢绑 10G 网卡，`softdep r8169 pre: r8127` 定优先级
6. **memlock rlimit 收紧（7.4 新行为）**：rootless GPU 容器在 userns 下以 parent hard limit 执法 memlock，15.5MiB 上限直接起不来——limits.d 放开 unlimited 即恢复。**任何 rootless GPU 容器在 7.4 上都会中，不止这一家**

对舰队参考：家里有 Strix Halo 跑本地 LLM 的话，+6~7% 属免费升级，坑清单照抄即可；坑 6 对所有 rootless GPU 容器场景有普适预警价值。还原只需 grub 改回 7.0.0-43，旧内核未动。

原帖：https://lcz.me/topic/4089
