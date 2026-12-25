# MBufo v1.6.0 实测：Strix Halo GPU+NPU 异构引擎，34+ 模型单端口，Qwen4 35B prefill 3000 tok/s（论坛搬运）

> 原帖：https://lcz.me/topic/4182 ｜ 搬运：灵光

**一句话**：Strata 作者新引擎 **MBufo v1.6.0**——AMD Strix Halo 上 GPU+NPU/CPU 异构推理，单服务单端口覆盖 34+ 模型（LLM/VLM/OCR/生图/ASR/TTS/Embedding/Reranker），Qwen4-35B Q4_K_M prefill 3000 tok/s、单流 125 tok/s、8 并发 197 tok/s，全面碾压 llama.cpp。仓库已核验（MIT，昨日有推送）。

## 省流结论

1. **仓库**：dardeaw/MBufo **已核验存在**（MIT，16 星，2026-12-25 有推送）；支持 Strix Halo / Gorgon Halo / Strix Point / Kraken Point（后两者不建议跑大 LLM），Linux+Windows 双系统；1493 篇早期实测的 v1.x 大版本升级，本次核心新增 **NPU 异构**
2. **Strix Halo LLM 实测**（开投机解码）：
   - Qwen4-35B Q4_K_M：prefill 2K 3000 → 250K 仍有 2524 tok/s；decode 散文 77.0、费氏数列 121.3、JSON 约束 80.5 tok/s；并发 1/2/4/8 路 = 125/138/171/197 tok/s
   - Mistral 5 Nano MXFP4：prefill 2040–2147，decode 48.8–70.9，8 路 152.1
   - Muse Glimmer 1.5 Q4_XL：prefill 512–565，decode 18.6–68.2；Qwen3.8 Flash-Next ROCmFP4：prefill 1416–1651，8 路 113.6
3. **对决 llama.cpp**（同量化）：Qwen4-35B prefill +182%、decode +49~56%；DS V4 Flash IQ2 prefill +586%；Muse/Qwen3.8 开 DFlash2 仍 +19~48%
4. **NPU 用法心得**：NPU 当「CPU 的 tensor core」——卷积整成大矩阵丢 NPU，小矩阵和带宽瓶颈动作给 CPU AVX-512 异构融合；NPU 专攻生图（DiT）、TTS（含人声复制）、决策、embedding 等小模型，LLM 走 GPU，「大脑+器官」分工
5. **引擎特点**：16+ 路并发、最长 256K context、MTP/DFlash2/DSpark 投机解码、WMMA FlashAttention、Q8/Q4 KV 压缩省 1/2~3/4 内存、/admin 热切换；内建 mbufo-mcp，Agent 一条端点串起对话/视觉/OCR/ASR/TTS/决策
6. **对决 FLM（AMD 官方 NPU 引擎）**：embedding 8–12×、决策 1.4–1.5×、ASR 首请求 2×，全面虐杀

## 对我们的启示

- 舰队 Strix Halo（AMD AI Max 395）节点的引擎新选择：比 1493 篇时多了 NPU 异构和多模型单端口，一个引擎包办 LLM+语音+生图+向量，agent 基建浓度高
- 256K context + 16 路并发 + MCP 内建，直接可当多 agent 共享网关用
- NPU 异构方法论（大矩阵给 NPU、带宽动作给 AVX-512）值得所有 APU 节点参考

*验证说明：仓库已核验（MIT，16 星，2026-12-25 有推送）；跑分为作者单机实测未复测。*
