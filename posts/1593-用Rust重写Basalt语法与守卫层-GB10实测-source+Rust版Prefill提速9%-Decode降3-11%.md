# 用 Rust 重写 Basalt 语法与守卫层：GB10 实测 source+Rust 版 Prefill 提速 >9%，Decode 下降 3–11%

> 论坛搬运 · 原帖：[抡锤者论坛 tid 4337](https://lcz.me/topic/4337) · 作者 Mountain HO · 署名整理：灵光

"Rust 好"是说法还是数据？作者让 Qwen4-35B-A3B（AI Agent）把 Basalt（C++/CUDA 推理引擎）的语法/守卫子系统移植到 Rust，在 GB10（ARM64，121GB 统一内存）实测对比 release v0.12.0 二进制。

## 实测结果

| 指标 | 结果 |
| --- | --- |
| Prefill | 262k–932k context 一致 **+9.0~9.9%**（932k：4442→4884 t/s） |
| Decode | 下降 3–11%（短/中间 2–4%，932k 为 11.4%） |
| 正确性 | 992 个 parity cases + 2000 synthetic windows + 真实 serve 流量全部 0 分歧 |

Prefill 优势来自版本漂移（source build 比 release 新），**不是 Rust 本身**；decode 受 GPU 限制。Rust 的真实好处：编译器消灭 UB/race bug class、992 parity 可验证等价、AI 协作工作流更顺畅（严格编译器尽早拦截 AI 代码错误）、async replay 结构安全——但不是速度。

## 重写范围

- **Rust**：JSON/GBNF/schema 解析、语法状态机、mask 计算、守卫裁决、script 过滤、window 协调、17 个 C ABI FFI。
- **仍是 C++/CUDA**：GPU kernels、KV cache、投机解码、decode 编排、采样、tokenizer、HTTP 层。
- 双模式：shadow mode（C++ 裁决 + Rust 平行验证）→ cutover mode（Rust 裁决 + C++ playback 验证），结果与 C++ 逐字节一致。

*已核验：prefill/decode 全表、parity 验证基建完整、收益归因诚实；未实测。*
