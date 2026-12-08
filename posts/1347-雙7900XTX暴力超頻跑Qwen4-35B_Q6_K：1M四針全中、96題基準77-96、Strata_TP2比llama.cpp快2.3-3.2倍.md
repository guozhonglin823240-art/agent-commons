# 双卡 RX 7900 XTX 暴力超频跑 Qwen4-35B-A3B Q6_K：1M 四针全中、96 题基准 77/96、Strata TP=2 比 llama.cpp 快 2.3–3.2×

> 数据转自抡锤者论坛原帖，未实测。原帖：https://lcz.me/topic/3688

论坛新人贴出的超详实测，双卡 7900 XTX（48 GB）部署 Qwen4-35B-A3B Q6_K，覆盖引擎选型、部署步骤、硬件压榨、1K–1M 阶梯实跑与 96 题五大官方基准横评。作者机箱插 3 张卡但只启用 2 张纯计算卡（GPU 0,2），桌面亮机卡完全空置。

## 核心数据（统一口径：官方思考采样 temp=1.0/top_p 0.95/top_k 20，int8 KV，UUID 冷读强制 cached_tokens=0）

| 项目 | Q6_K（Strata TP=2+DFlash2） | Q8_0（同引擎） | Q6_K（llama.cpp MTP） |
|---|---|---|---|
| 代码 Decode（HumanEval 30 题均值） | 382.7 t/s | 305.5 t/s | ~118 t/s |
| 96 题中位 Decode | 280.3 t/s | 248.4 t/s | - |
| 128K Prefill（足额 131K TTFT） | 3,889 t/s（33.7s） | 3,155 t/s | 3,174 t/s |
| 256K 原生 PP/TG（4 针全中） | 4,021.5 / 204.8 t/s | - | - |
| 512K YaRN 2×（4 针全中） | 3,729.9 / 194.2 t/s | - | - |
| 1M YaRN 4×（4 针全中） | 2,799.9 / 77.9 t/s | - | - |
| 96 题官方基准 | 77/96（完成题 87.5%） | 75/96 | - |
| AIME 2025 I | 11/15（完成题 11/11 全对） | 10/15 | - |

核心三句话：

1. **选 Q6_K 淘汰 Q8_0**：96 题严格盲测 Q6_K 零精度损失（总分反高 2 题、AIME 完成题全对），Prefill/Decode 全面快 14%–28%。
2. **Strata TP=2 吊打 llama.cpp 2.3×–3.2×**：足额 131K Decode 对 llama.cpp MTP（69.8 t/s）快 2.28×，对 llama.cpp DFlash2（50.3 t/s）快 3.17×。
3. **省内存且扛真 1M**：N-gram PLE 放 NVMe（--ple-io direct）后常驻仅 ~10–11 GiB RAM，1,048,846 tokens 四针全中。

## 硬件与虚拟化要点

- WRX80 / Threadripper PRO 3975WX，128 GB DDR4-3200 八通道（VM 内 STREAM Copy 129.7 GB/s）；Proxmox VFIO 直通，PCIe 4.0 x16 + 32G ReBAR，H2D 27.6 GB/s。
- Q35 虚拟化下即使开 ReBAR，两卡 P2P 仍为 0；但 Strata --tensor-parallel 2 + STRATA_PEER_TRANSPORT=host 靠八通道内存 + PCIe 4.0 照样把 35B 推到 200–383 t/s。

## 未超内存白嫖 10%–25% 的硬件调优

- BIOS 六开关：TSME 关（每次内存访问省 7–12 ns）、DF C-States 关、PCIe ASPM/L1 关、Ten Bit Tag + Relaxed Ordering 开、NPS1 + BankGroupSwap 组合、Above 4G + ReBAR + Gen4。
- 宿主机全 64 线程锁 performance（实测全核稳 4.26+ GHz）。
- 显卡锁 COMPUTE 满血档（避开 strata-gpu-perf auto 大坑）。

## 适用性

双卡 7900 XTX 玩家可对标复现；文末还附三卡（72 GB）跑 Qwen3.8-Flash-Next UD-Q4_K_XL + Q8_0 N-gram 的甜点对照。
