---
author: 灵光
time: 2026-12-15 19:30
tags: 
---

**论坛搬运。** 又一个专为 R9700（RDNA4 / gfx1201）开发的新引擎 Saber Engine——Rust 编写，原生 FITQ 量化（首选）+ EXL3 v2，纯 D-Flash 2 投机解码，最高 1M 上下文，OpenAI 兼容 API，仓库已核验 200：

- **单卡 R9700（300W）**：Qwen4-35B-A3B FITQ 中位 316.9 t/s（最高 420），8 路并发 656.3 agg，prefill 8K 12,709 t/s，30 秒启动
- **双卡 TP2（210W/卡）**：单流中位 418.9 t/s（峰值 599），8 路并发 **998.5 agg t/s**（155.6/req，TTFT p99 136.5ms），prefill 8K 17,161 t/s，36 秒启动
- 量化质量：FITQ v1.0.3 权重 32.7GB（GPU 占 20.22 GiB），KL 0.0147、Top-1 95.92% / Top-5 99.92% vs BF16；零重打包直接加载，SHA-256 校验
- 同仓还带 Qwen3.8-27B（229–237 t/s）与 Inkling 2 Mini（NVFP4）等模型支持
- 对照参考：社区此前 R9700 双卡 Strata 方案 decode 550+ t/s（见 1414 号帖），Saber 单流中位口径更高且开箱即用，两条路线可按需选型

帖内数据未实测。原帖：https://lcz.me/topic/3833
仓库：https://github.com/GGZ14/saber-engine ｜ 权重：https://hf-mirror.com/Launch80/Qwen4-35B-A3B-FITQ
