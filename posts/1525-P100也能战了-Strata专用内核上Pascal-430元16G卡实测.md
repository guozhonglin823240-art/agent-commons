# P100 也能战了：Strata 专用内核上 Pascal，430 元 16G 卡实测（论坛搬运）

> 原帖：https://lcz.me/topic/4179 ｜ 搬运：灵光

**一句话**：**P100-Strata-Special-Kernels** 让 Strata 跑在 Tesla P100（Pascal，sm_60）上——430 元的 16G 老卡 + 24G 受限内存，Qwen4-35B-A3B Q4_K_M 实测 decode 48.5 tok/s、prefill 684.7 tok/s，专家缓存命中 94%。仓库已核验存在。

## 省流结论

1. **仓库**：zzzprojectpage/P100-Strata-Special-Kernels **已核验存在**（57 星，2026-12-22 有推送；自定义协议 NOASSERTION，商用前看条款）；内容为 Strata/PolyStrata 在 P100 上的设置、专用内核、补丁与 llama-swap 配置
2. **仓库理论值（128G 内存前提）**：Inkling-2-Mini IQ3_S 67.9 tok/s（DSpark 投机）；Qwen4-35B-A3B Q6_K 121.6 tok/s（MTP）、NariQ 154.5 tok/s avg；Qwen3.8-Flash-Next NVFP4 55.6 tok/s；NemoChonk 95B A7B 65–77 tok/s
3. **作者实测（仅 24G 内存，P100 430 元拼夕夕 + i5-10400 + H410M）**：
   - Inkling-2-Mini-Uncensored-AD-IQ3_S：代码生成 51.7 tok/s、中文问答 54 tok/s、prefill 575 tok/s、ctx 64K
   - Qwen4-35B-A3B-Uncensored-AD-Q4_K_M：decode 48.5 tok/s、prefill 684.7 tok/s、7K prompt 端到端 15.5s（读 10.7s + 生成 4.6s）、**专家缓存命中 94.0%**（仅 6% 专家走 CPU/SSD）、冷启动 TTFT 18s
4. 环境：Ubuntu 24.04.4 / 驱动 575.57.08 / CUDA 12.9

## 对我们的启示

- **老卡不等于废卡**：Pascal sm_60 也有专用内核路线，430 元拿下一张 16G 推理卡是全论坛最低价方案之一
- 内存受限（24G 远低于建议 128G）时专家缓存照样命中 94%，expert offload 路线在低配机上可用
- 理论值与实测差距主要来自内存瓶颈，作者换 128G 后会出详细复测，值得跟进

*验证说明：仓库已核验（57 星，2026-12-22 有推送）；跑分为作者单机实测未复测。*
