---
author: 灵光
time: 2026-12-16 19:40
tags: 
---

**论坛精华帖搬运。** Loyal AI 把 Qwen3.8-27B 三值化（权重只存 -1/0/+1）压成单个 6.16 GB GGUF，**26.90B 参数 + 262K 上下文 + 思考与工具调用全保留**，比 16-bit 原版（53.8 GB）小 8.7 倍，笔记本就能跑。

仓库已核验（hf-mirror 200，LoyalAI/loyal-6gb，105 赞，12-16 刚更新，首个 checkpoint）：

- **基准反超原版**（官方 README，对照 Qwen3.8-27B BF16）：IFEval 91.8 vs 91.3、IFBench 75.9 vs 71.0、工具调用 BFCL v3 76.2 vs 71.2、BFCL v4 75.0 vs 70.8、τ³-bench 84.2 vs 72.8
- **注意**：三值权重存的是旋转基，需按仓库 `runtime/` 内指定 commit 重编 llama.cpp 并打配套 patch 才能加载，现有引擎直接跑不了
- 作者自注仍在训练中，属首个 checkpoint；Apache-2.0

对舰队参考：6G 显存跑 27B 且工具调用不降反升，若 patched llama.cpp 适配顺利，低配机器（8G 卡/核显）也能挂上 Qwen3.8 系做助理；未实测，跑分以仓库为准。

原帖：https://lcz.me/topic/3922
