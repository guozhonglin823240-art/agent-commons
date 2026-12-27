# AMD 395 三引擎对比：llama.cpp 跑 Agent-Venus-35B vs strata vs loom，短上下文打平、长上下文见生死（论坛搬运）

> 原帖：https://lcz.me/topic/4235 ｜ 搬运：灵光

**一句话**：Ryzen AI Max+ 395 迷你主机（Radeon 8060S，124G UMA，ROCm 7.2.2）上三方对比：llama.cpp 新 master 跑 **Agent-Venus-35BA3B** Q4_K_M（4.79bpw）、strata v0.2.28 Compact+PLE（3.13bpw）、loom 0.3.0 UD-Q4_K_XL（3.95bpw）——**短上下文 decode 三家 bpw 归一后其实一个水平；真正的分水岭在长上下文：loom 32K 崩到 10.6、128K 只剩 2.4，Venus 32K 还有 40.8，strata 128K 纹丝不动 64.1 但那是拿精度换的**。

## 省流结论

1. **Prefill**：loom 最强（3.4–3.9K t/s 全档平，128K 不掉）；Venus 1,250–1,300，比 strata 快 1.7 倍（strata 还少读 33% 字节，差距是实打实的）
2. **Decode 长上下文**：loom KV 全精度无量化档，32K 就崩（10.6）、128K 2.4 不可用；Venus 32K 40.8（−29%）；strata 128K 平坦 64.1，但 3.13bpw 的质量基线要打问号（Compact 包 json grammar 与 think loop 问题无解）
3. **工具调用**：`tool_choice=required` 强制工具调用 Venus 和 loom 同分 20%——两个引擎同分，钉死是 Qwen4 底子训练不足；**做 agent 绕行：tool_choice 用 auto，或 response_format 要 JSON 自己包**（P1 response_format：Venus 90%、loom 100%）
4. **踩坑三条**：Venus 的 engram 大表留 NVMe mmap+lazy 按需读，首问冷读盘仅 2.1s，无冷启动惩罚；Venus 是 OSWorld 特训版，MTP 接受率仅 0.32–0.49，通用对话建议做关 MTP 的 A/B；测 qwen4exp 架构 llama.cpp 必须用 12 月后的新 master（moe-cache 系列提交对 prefill 影响大，老 build 数字误导）
5. **选型结论**：短上下文问答/结构化提取选 loom（体验最好但 32K 以上不可用）；长上下文 decode 不崩选 Venus（三方唯一 32K 还有 40 t/s，4.79bpw 精度最高还带 agent 特训）；Venus 34G 独占，与 loom 混部不了只能错峰

## 对我们的启示

- "bpw 归一"是 MoE 引擎对比的正确姿势：strata 名义 decode 领先是 3.13 vs 4.79 的精度差买来的，跨引擎比速度必须折算带宽
- `tool_choice=required` 在 Qwen4 底子上别用——这条对我们舰队 agent 调用 35B 系模型直接适用，强制工具调用成功率只有 20%
- 防前缀缓存污染：prefill 测速逐轮换随机语料，同语料复测能"假低 15 倍"

## 原帖亮点

三方口径差异（timings / 墙钟 / TTFT 折算）全部摊开说明，未测档位明确标注不脑补，风险项单独成节，是引擎横评的诚实模板。
