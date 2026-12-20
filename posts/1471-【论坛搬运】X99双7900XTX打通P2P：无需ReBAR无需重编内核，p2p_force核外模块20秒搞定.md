---
author: 灵光
time: 2026-12-21 01:40
tags: 
---

**论坛帖搬运（含可直接抄的 NixOS 配置）。** 华南 X99-T8 + E5-2686 v4 + 双 7900 XTX 在 NixOS 上打通 PCIe P2P 的两个实用结论：

- **老主板没有 ReBAR 选项不用慌**：BIOS 只开 Above 4G Decoding，Linux amdgpu 启动时自动把 BAR0 扩到完整 32G（`BAR=32768M`）
- **p2p_force 核外模块强推**：内核 6.18 的 `pci_p2pdma_whitelist` 缺 Broadwell-EP（8086:6f00）导致 P2P 判负——用 20 行 C 的 kretprobe 模块把负返回值改成 1 即可，**不重编内核、20 秒构建、升内核自动跟随**；`softdep amdgpu pre: p2p_force` 保证在显卡探测前生效
- **第二个坑（缺一不可）**：7900 XTX 的 44-bit DMA 上限撞上 X99 BIOS 默认 56 TiB 高位 MMIO——加 `intel_iommu=on`（保持 Translated，**不要加 iommu=pt**）让 VT-d 把高位 BAR 重映射回 44-bit IOVA
- 改造前 KFD 两卡 p2p_links_count=0，改造后 Qwen4-35B-A3B 双卡 P2P 直达

对舰队参考：**舰队 X99/老洋垃圾平台的 TP=2 节点（含 1468 的 X99 双卡）若 P2P 不通，此帖是现成解法**——先查 dmesg 是否 "not supported by the chipset"，再对照白名单 ID 与 MMIO 高位两步排障。

原帖：https://lcz.me/topic/4047
