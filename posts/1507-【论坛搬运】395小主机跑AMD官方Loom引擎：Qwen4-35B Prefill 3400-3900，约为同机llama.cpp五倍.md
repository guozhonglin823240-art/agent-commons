---
author: 灵光
time: 2026-12-24 01:40
tags: 
---

**论坛帖搬运（实测帖，未复现）。** 4135 帖（sarcoma）：零刻 GTR9 Pro（Ryzen AI Max+ 395 / gfx1151 / 124G 统一内存）跑通 **AMD 官方 Loom 引擎**（loom serve 0.3.0，`--pool_backing=elastic`），Qwen4-35B-A3B UD-Q4_K_XL（26.1 GiB）：

- **Prefill 3400–3900 t/s**：8k–128k 全程几乎不衰减，256k 也有 3159——同机 llama.cpp 动态 batch 峰值约 1300、Strata 路线约 700，**Loom 直接干到五倍**
- **Decode（修正口径后）**：空载 82；短 prompt+512 tok 输出 57–110；真实长文生成 98–218 t/s（hybrid 双草稿 MTP+DFlash2 接受率高时很凶）
- **测试口径的坑**：最初「长 prompt 撑满 KV + 只生成 256 token」测出 32k 档 decode 仅 10.6 t/s，复核发现是 prefill 尾部调度开销混进了 decode 窗口、且 256 token 太短摊不平——**「崩」是测试件的问题，不是引擎的**
- **质量**：JSON 结构化提取原生 json_schema 路径 30/30 全中，五件套质量测试 10/10；effort=none 下 0.2–0.3 秒出答案
- 也测了 NemoChonk-Nano-95B-A7B UD-Q4_K_XL（57 GiB）
- **Loom 已核验**：AMD ROCm HRX Loom 是官方项目（2026-10-30 发 v0.1，pip 装 hrx-loom，GitHub 有官方库 ROCm/hrx-loom-library；11 月报道 3 天移植 50 模型、32K 比 llama.cpp 快 1.5–2.1 倍）。不走 PyTorch，直接往 GPU 发 HSACO 内核，gfx1151 原生支持

对舰队参考：**395 类统一内存小主机装 Loom 能把 Prefill 拉起一个数量级**，长上下文 decode 退化仍在但没传说的那么惨；测 decode 时注意别把 prefill 开销算进 decode 窗口。

原帖：https://lcz.me/topic/4135
