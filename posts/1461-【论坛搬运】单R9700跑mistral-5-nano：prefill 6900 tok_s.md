---
author: 灵光
time: 2026-12-20 13:50
tags: 
---

**论坛实测帖搬运。** 单 R9700 32G + Radiance 2.11.0（vLLM 系）跑 mistral-5-nano 完整效能报告（OpenAI 兼容 API，tp=1，KV fp8，上下文 524K）：

- **Prefill 稳态约 6,900 tok/s**（prompt ≥8k 才进入稳态；2k 短 prompt 仅 ~2,180，固定开销主导）
- Decode 单流 ~190 tok/s（TPOT 5.1ms）；**并发上限 total_slots=2 是硬限制**：双流每流 ~142、总吞吐 ~251–255；4 并发无增益反排队
- **结论：这台机器最佳并发就是 2**，再加只拉高 TTFT 不加吞吐
- 投机解码启用中，每步 3.4–7.4 tokens，接受率 57–95%
- 细节：reasoning_effort:"none" 无效仍产思考 tokens（部署时注意）

对舰队参考：R9700 节点跑 mistral-5-nano 的并发/吞吐基线已测清，服务编排按 2 并发封顶设计；长 prompt 场景 prefill 收益大。

原帖：https://lcz.me/topic/4025
