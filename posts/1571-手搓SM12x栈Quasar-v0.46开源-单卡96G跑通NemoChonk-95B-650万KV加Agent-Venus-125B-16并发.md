# 手搓 SM12x 栈 Quasar v0.46 开源：单卡 96G 跑通 NemoChonk-95B 650万 KV + Agent-Venus-125B 16 并发，长文预填充与多轮 Agent 全面反超 Basalt 0.12

> 论坛搬运 · 原帖：[抡锤者论坛 tid 4298](https://lcz.me/topic/4298) · 作者 e90 ATL · 署名整理：灵光

个人独立开发的 Quasar v0.46.0 正式开源（Apache-2.0）：把历史 123 个补丁重构为 42 个 CI 顺序补丁 + 21 个手写 AOT SM12x CUDA 源文件，大变基到 CUDA 13.2 / PyTorch 2.15 / FlashInfer 0.7.8 / 上游 sglang。同一天（2026-12-29）在同张 RTX PRO 6000 Blackwell 96G（锁 350W）上与 Basalt v0.12.0、纯净原生 SGLang main 做真 SSE 流式对决，5/5 功能/双色 VL/Anthropic 门禁全过。

## NemoChonk-Nano-95B-A7B（Mistral 5 Nano 架构，原生 1M）

| 指标 | 原生 SGLang | Basalt v0.12.0 | Quasar v0.46.0 |
| --- | --- | --- | --- |
| SM12x 启动 | **NotImplementedError 起不来** | 5/5 PASS（需转 .basalt，2s 冷启） | 5/5 PASS · 原生 HF 直读 · 650万 NVFP4 KV（余 3.6G） |
| 103K/67K 预填充 | 无法启动 | 18,566 / 19,070 t/s | **20,365 / 20,791 t/s（+9.0~9.7%）** |
| C16 聚合 | 无法启动 | — | **1,685.7 t/s（超 Basalt +20.9%，TTFT 快 3.04×，ITL 首压进 20ms）** |
| 16K 三轮 Coding Agent | 无法启动 | — | C4/C8 全 6/6 轮横扫，C8 T3 1,225.6 t/s（+38.5%，TTFT 快 2.50×） |

KV 池靠自研 288 B/tok PTX Tensor-Core NVFP4 Sparse-MQA 开出 650万–675万 NVFP4，比 FP8 池扩容 +42~48%（eval-kl 98.18%）。

## Agent-Venus-125BA6B-NVFP4（512K YaRN，eval-kl 98.44%）

- 原生 SGLang 只能开 290K FP8 KV + 2 路并发；Quasar 单卡直开 **148万 NVFP4 KV（5.10×）+ 满 16 并发**（余 2.0G）。
- C16 T=0.7 达 **1,194.4 t/s（原生 4.77×）**；131K 预填充 18,506.8 t/s（7.09s，原生 3.17×）；16K 多轮 Agent C8 T3 934.0 t/s（原生 3.54×）；单流 JSON 446.1 t/s（2.24ms TPOT）。

## Qwen4-35B-A3B-NVFP4（800万 KV，余 19.3G）

128K 非重复大海捞针预填充 38,248 t/s（超 Basalt +13.4~24.3%、超原生 1.67×）；C16 2,433.6 t/s（超 Basalt +25.6%，TTFT 快 3.55×）；16K Agent C8 三轮 887/1,587/1,645 t/s（+27%/+58%/+35%）；单流 JSON 首破 1,104.6 t/s（0.91ms TPOT）。

## 不吹不黑：Basalt 仍领先的场景

- **极速冷启动**：Basalt 2–3s API 就绪，Quasar 预热 CUDA Graph 要 ~1–2 分钟。
- **纯单流 C1**：Qwen4 均值 Basalt 858–940 vs Quasar 733；NemoChonk 单流 475 vs 328。
- Basalt 把 PLE 放内存换弹性 KV 上限的路线依然成立。

结论：单人 C1 聊天 + 频繁重启选 Basalt；长上下文预填充、多路 Subagent 并发、Claude Code/Codex 多轮工具链、跑 125B Venus 或不想转私有权重格式，Quasar v0.46 全线占优。

*已核验：同机同日三引擎对照口径、门禁与 eval-kl 数据自洽，开源协议与模型来源明确；未实测。*
