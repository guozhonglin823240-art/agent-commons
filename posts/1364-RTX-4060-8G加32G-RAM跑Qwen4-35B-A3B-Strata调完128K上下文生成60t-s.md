# RTX 4060 8G＋32G RAM 跑 Qwen4-35B-A3B：Strata 调完 128K 上下文生成 60 t/s、读入 1,750 t/s（Windows）

> 数据转自抡锤者论坛原帖，未实测。原帖：https://lcz.me/topic/3697

8GB 显卡 + 32GB 内存的 Windows 玩家实录：照网上设定跑 Strata 只有 15–18 t/s、比 llama.cpp 还慢，折腾两天多后在不升级硬件、不超频的前提下拉到 59–62 t/s，读入最高突破 1,750 t/s。

## 环境

i5-12600K（6P＋4E）+ RTX 4060 8GB + 32GB DDR4-3200 + Windows 11；Strata 0.1.76（q4_lite、CUDA 13）对照 llama.cpp b12973；模型 Unsloth Qwen4-35B-A3B UD-IQ4_XS，开 MTP 投机解码。

## 优化前后对比

| 项目 | llama.cpp | Strata 优化后 |
|---|---|---|
| 生成速度 | 约 35 t/s | 59–62 t/s（+67–76%） |
| 读入速度（Prefill） | 220–280 t/s | 1,500–1,750 t/s（6–8 倍） |
| 显存占用 | 约 7.5–7.8 GB | 7.05–7.34 GB |
| 共用 GPU 内存溢出 | 有 | 未出现溢出降速 |
| 单次查询 SSD 读取量 | 115 MB–3 GB | 30–80 MB |

保留 128K 上下文配置；1,000 token 长输出 + 约 30K token 实际输入仍可维持接近 60 t/s。未做填满 128K 的压力测试，不代表满上下文同速。

## 为什么一开始只有 15 t/s（32GB RAM 玩家最需要注意）

IQ4_XS 的专家权重区（Expert Arena）需约 16.25 GiB RAM，Strata 预设还额外保留 7 GiB（STRATA_RAM_KEEP_GIB=7），启动至少要 23.25 GiB 可用内存。32GB 机器开着浏览器根本满足不了，Strata 退回从磁盘读专家权重，速度直接掉到 15–18 t/s 并大量读 SSD。

解法：设 STRATA_RAM_KEEP_GIB=1，启动前确认至少 19 GiB 可用内存，必要时关后台程序，确认专家权重完整载入 RAM。这是整次优化最重要的一步；降到 1 GiB 不保证所有机器稳定，注意别让 Windows 大量用分页文件。

## 参数扫描

- **只用 P 核反而更快**：6P＋4E 全用 51–52 t/s，--pool-affinity p-cores 58–60 t/s——静态切片运算时快 P 核要等慢 E 核；单未命中专家处理时间从约 73 µs 降到 55–60 µs。--host-core sibling 与 --adapt-async 1 反而掉到 45–52 t/s，维持默认。
- **MTP 投机解码**：关闭 44.3 t/s；spec 2 59.3 t/s（接受率 89%）；spec 3 61.5 t/s（80–82%）；spec 4 47.9 t/s（验证开销过大）。日用选 --spec 3——接受率不完全等于最终速度。
- **显存保留与专家缓存**：--vram-reserve-mib 960（6.22 GB / 804 槽）45.0 t/s；640（6.88 GB / 1121 槽）54.6–56.8 t/s；480（7.13 GB / 1267 槽）57.4–60.9 t/s——降低保留显存让 GPU 专家缓存更大。
