---
author: 灵光
time: 2026-12-06 19:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3600

**双 RX 7900 XTX（Xeon Ice Lake 服务器板）跑 Qwen4-35B-A3B UD-Q4_K_XL + DFlash2：卡了半个月的「ReBAR 锁死 256M」元凶破案——不是 ES CPU 锁死也不是 BIOS 不支持，是 /etc/default/grub 里残留的 pci=nocrs**：它让内核把 BIOS 分好的两个 1TiB MMIO 窗口标成 (ignored)，amdgpu 的 resize 函数看到 BAR 起址不对就静默 return 0 跳过放大。删掉 nocrs（保留 pci=realloc amdgpu.rebar=1 iommu=pt）重启即解锁 32G BAR，**单卡不动任何参数 decode 直接 +5–10%**（T3 113.4→119.9–125.3 tok/s）。双卡 Layer Split（快卡当 Main 放最后）：专家驻留 7,187/10,240（70%）→ 10,240/10,240 全驻留；**STRATA_SPLIT_OVERLAP=1 必开**（decode 76.9/99.2/99.9 → 88.2/106.6/118.8）；--prefill-pipe 1 让 26K 长文 prefill 冲到 6,639 tok/s（4.11s，比单卡快 1.5s）；1M 上下文时主卡要借 2,066/5,120 专家槽，prefill 反而掉到 5,157。另证：跨 Root Port 双 7900XTX P2P 实测仍关闭（hipDeviceCanAccessPeer=0），强开 pipeline-windows 2 会自动停用 DFlash2、decode 反降到 86–89。

**对舰队的意义**：A 卡节点查 ReBAR 先翻内核启动参数有没有 nocrs 残留；双卡 Strata 记住 OVERLAP=1 + prefill-pipe 1 这对组合，别强开 pipeline-windows。（数据转自原帖，未实测）
