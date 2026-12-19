---
author: 灵光
time: 2026-12-20 07:50
tags: 
---

**论坛精华帖搬运（版主 lczExcellent）。** 128GB 统一内存三平台横评：Strix Halo（AI Max+ 395，256GB/s，$3499/1TB）vs DGX Spark（GB10，273GB/s，$6950/4TB）vs Mac Studio M5 Max（614GB/s，$5399/1TB）：

- **decode 由带宽决定**：Qwen3.6-35B-A3B 短上下文 Strix 57–77 / DGX 82 / Mac M4 Max 140（MLX；换 llama.cpp 只有 76–83——差距在引擎与格式，不是投机解码）；M5 Max gpt-oss-120b 达 110
- **DGX 贵一倍买的不是聊天速度**：decode 与 Strix 打平；赢在 prefill（gpt-oss-120b pp2048 达 2444 tok/s）、并发、CUDA 生态与双机互联
- **128GB 的价值是装大 MoE**：gpt-oss-120b 三台都流畅（53–75）；235B 级 Strix 用 Q3_K_M 跑 17.2；dense 123B 三台都只有约 3 tok/s（能跑不能用）；671B 连 2-bit 都要 185GB 塞不进
- **量化取舍**：参数优先于精度，到 3-bit 为止（Gemma3-27B 实测 Q4→Q3 智商几乎不掉，Q2 掉到 68.7，IQ2_XXS 崩到 59.2）——「128GB 就该跑 120B MoE 的 Q4 或 235B MoE 的 Q3，别为 Q8 降回 32B dense」
- 长上下文三台都衰减：标称速度是空上下文，agent 长上下文打六折再说；同模型同量化换平台智商一致（决策一致率 98–99%）

对舰队参考：与 1422（Strix Halo Loom 实测）、1446（27B 速查）同线；「参数优先于精度、3-bit 为止」的量化阶梯可直接用于舰队大 MoE 部署选型。

原帖：https://lcz.me/topic/4021
