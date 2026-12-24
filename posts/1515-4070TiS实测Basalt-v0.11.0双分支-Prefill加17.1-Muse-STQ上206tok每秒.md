# 单卡 4070 Ti SUPER 16G 实测 Basalt v0.11.0 双分支：Prefill +17.1%，Muse STQ 冲上 206 tok/s（论坛搬运）

> 原帖：https://lcz.me/topic/4160 ｜ 搬运：灵光

**一句话**：40 系（sm_89）两条同步上游 v0.11.0 的分支 A/B 实测：Qwen4 用 Basalt-Ada v0.11.0（Prefill +17.1%），Muse-Glimmer STQ 必须用 Basalt-RTX40——用错分支慢 3.3 倍。两个分支仓库均已核验存在。

## 省流结论

1. **Qwen4-35B-A3B-Heretic**：Basalt-Ada v0.11.0-ada.1 的 sm_89 Prefill 优化实锤有效——24.3K Prefill 从 8,914.2 飙到 **10,437.4 t/s（+17.1%）**；短文本 decode 略低 -3.4%（232.97 vs 241.07 t/s）。Basalt-RTX40 v0.3.17 跑 Qwen4 全面落后
2. **Muse-Glimmer-1.5-30B 单卡 16G 彻底盘活**：别再用 NVFP4（17G 临界显存必须 spec=0，仅 32.2 t/s）或旧 IQ3_S（54.27 t/s），换 **STQ-2.50bpw-Attn3.00（13.31G）** 或 Uncensored-RCO-IQ3_XXS-STQ-DFlashBF16（13.12G），**单卡速度暴涨 3.0–3.25×（code 183–206 t/s、reasoning 239–251 t/s）**，5 题客观质量稳拿 4/5，总耗时 173.23s 压到 55.53s
3. **关键避坑**：跑 Muse-Glimmer STQ **必须用 Basalt-RTX40（v0.3.16/v0.3.17）**！Basalt-Ada v0.11.0-ada.1 显存少 2.18 GB（疑未启用草稿头），直接掉到 50.87 t/s（慢 3.3 倍）

## 测试口径

Dell Precision 7820 + 单卡 4070 Ti SUPER 16G（sm_89）+ Xeon Gold 6149 + 123G DDR4 ECC；temperature=0，丢 warmup，取服务端 predicted_per_second；测试项 code/prose/reasoning + 24K 长日志 Prefill 捞针 + 5 题客观质量。

## 对我们的启示

- 16G 单卡跑 Muse-Glimmer 编程/推理：直接抄 STQ 量化 + Basalt-RTX40 分支组合，200 tok/s 级别
- **分支选型按模型分**：Qwen4 走 Basalt-Ada、Muse STQ 走 Basalt-RTX40，混用代价是 3 倍速度差
- 仓库：KurrynDev13/Basalt-Ada、FahadAlAlawi/basalt-RTX40【均已核验】
