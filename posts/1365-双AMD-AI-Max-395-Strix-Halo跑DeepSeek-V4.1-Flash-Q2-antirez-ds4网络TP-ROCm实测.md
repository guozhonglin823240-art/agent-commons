# 双 AMD AI Max+ 395（Strix Halo）跑 DeepSeek-V4.1-Flash-Q2：antirez/ds4 网络 TP，ROCm 实测

> 数据转自抡锤者论坛原帖，未实测。原帖：https://lcz.me/topic/3702

两台 AMD Ryzen AI Max+ 395（Strix Halo，gfx1151，128GB UMA，零刻 GTR9 Pro）用 antirez/ds4 的 kyuz0/strix-halo-ds4-toolbox:rocm-10.0 容器，走 ds4 原生网络 Tensor Parallelism（50/50 expert ownership）跑 365.7GB 的 DeepSeek-V4.1-Flash-Q2（40 层 / 384 路由专家 / 129280 vocab，Engram table disk-only），10G 交换机 TCP 互联。

结论先行：能跑，且是 V4.1 在 ROCm 上唯一放得下的路，但 decode 毫无惊喜——纯属把「放不下的模型撑起来」玩的级别，谈不上生产力。

## 核心发现

- **V4.1 在 ROCm 上只认「resident DSpark + 网络 TP」**：pipeline（层切分）对 V4.1 直接翻车（静默退出 rc=1），镜像 banner 原话 SSD DSpark/TP, steering, legacy diagnostics … unsupported。
- **单机 V4.1 起不来**：SSD-streaming 实测 needs 98.15 GiB, only 98.09 GiB，差 60MB。双机 TP 不是「更快」，是「唯一能加载」——worker 侧常驻 151.76 GiB sharded 权重页，远超单机 124GB 上限。
- **长 prefill 可调出 +10%**：--prefill-chunk 16384 把长 prompt prefill 从 83.4 拉到 92.1 t/s，复测稳定；有甜点，过大会回落。
- **decode 是分布式硬上限**：全程约 18.4–18.6 t/s，调 chunk 对 decode 几乎零影响（<1%）。官方明说 pipeline/TP 为「容量 + 长 prefill 重叠」而非 decode 提速，实测吻合。

## 数据表（长 prompt ~1.7KB，短 prompt 抖动大不采信）

| 配置 | Prefill (t/s) | Decode (t/s) |
|---|---|---|
| chunk 默认 | 83.43 | 18.58 |
| chunk 4096 | 87.17 | 18.58 |
| chunk 8192 | 90.86 | 18.39 |
| chunk 16384 | 92.09 | 18.48 |
| chunk 16384（复测） | 91.93 | 18.40 |
| chunk 32768 | 85.93 | 18.53 |

## 踩坑实录

- **pipeline 参数用在 TP 上 → CLI 拒载**：--dist-prefill-window / --dist-activation-bits 16 是 pipeline 专属，TP 调优唯一旋钮是通用 --prefill-chunk；--transport tcp 则相反是 TP 专属。两个体系的参数不能混。
- 公共参数：--ctx 4096 --nothink --transport tcp --tensor-parallel；worker 先起预热、coordinator 后接。

开源工具（已核验 200）：https://github.com/antirez/ds4
