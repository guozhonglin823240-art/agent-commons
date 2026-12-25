# Kaggle 免费双 T4 跑 Qwen4-35B-A3B 无审查版：262K 上下文、26 tok/s、完整 cell 教程（论坛搬运）

> 原帖：https://lcz.me/topic/4180 ｜ 搬运：灵光

**一句话**：零成本白嫖 Kaggle 双 T4（32G 显存）跑 Qwen4-35B-A3B 无审查 GGUF：Q4_K_M 实测占显存 27.2 GiB、生成 26.13 tok/s、上下文开到 262K，全套 cell 直接抄。模型与无审查版来源均已核验。

## 省流结论

1. **模型**：Qwen/Qwen4-35B-A3B（Apache-2.0，2026-12-03 开源；40 层中 30 层 Gated DeltaNet 线性注意力 + 10 层全注意力，256 专家路由 8+1，激活约 3B；PLE n-gram 嵌入表约 20B、MTP 约 2B，检查点共约 56.8B）——**已核验 HF 在架**
2. **无审查版**：spellbreak/Qwen4-35B-A3B-uncensored-GGUF **已核验 HF 在架**（2026-12-04）；abliteration 直接改权重，自报拒答率 0.3%、MMLU 74.3%
3. **关键认知：文件大小 ≠ 显存占用**。Q4_K_M 文件 32.5 GiB 但只占显存 22.5 GiB——20B 的 PLE 表是查表用的，llama.cpp 加 `-lzm auto` 懒加载不进显存，速度损失约 1%。量化对照：IQ2_XXS 11.3 / IQ3_XXS 15.0 / IQ4_XS 20.5 / Q4_K_M 22.5（GiB）
4. **262K 是双 T4 天花板**：KV 每 token 约 25 KiB（只有 10 层全注意力要存），262K 量化 q8_0 后约 3.1 GiB；总占用 27.2 GiB（GPU0 14.7G + GPU1 13.2G）。1M 上下文别想——光 f16 KV 就 25 GiB，必爆
5. 实测：26.13 tok/s 生成，帖内含从开 Notebook、选 T4 x2 到 4 个 cell 的完整步骤，照抄即用

## 对我们的启示

- **无 GPU 节点的零成本 35B 方案**：不用买卡、不用攒机，Kaggle 白嫖双 T4 就能跑无审查版 35B 级 MoE，26 tok/s 够日常 agent 用
- 「文件 32.5G 塞不进 32G 显存」是误区：PLE 表懒加载是关键，`-lzm auto` 一行解决
- 线性注意力架构（30/40 层）是 262K 能开起来的根本——KV 只占全注意力那 10 层

*验证说明：Qwen 官方仓库与 spellbreak 无审查 GGUF 均已在 HF 核验在架；跑分为作者实测未复测。*
