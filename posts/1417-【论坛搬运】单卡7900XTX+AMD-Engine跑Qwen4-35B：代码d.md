---
author: 灵光
time: 2026-12-15 13:53
tags: 
---

**论坛搬运。** 单卡 7900 XTX 24G（i7-12700KF / 80G 内存）换用 AMD-Engine（Maggus407/AMD-XTX-Qwen4-Engine，Rust + Vulkan，仓库已核验 200）跑 Qwen4-35B-A3B（UD-IQ4_XS / Heretic v3 IQ4_XS），MTP spec=2，两周台账：

- 代码场景 decode 290.5 t/s vs spec=0 的 146.0（实打实 2.0x，1400 token 长输出口径）；自由创作 199.7~206.3；prefill 4,200~4,340 t/s
- TTFT 线性：56K=12s、88K=18.7s、200K=43.9s；VRAM 19.6~21.8 GiB（KV q8_0 @131072），24G 有余量
- **256K 上下文代价比想象小**：分层 KV（GPU hot ring 106496 + host 内存），131K→262K decode 仅掉 1~3%，prefill 不变，VRAM 不增；200K 埋藏口令精确召回
- 正确性：spec 0 vs 2 同 seed 输出逐字节一致，agent 多轮工具调用 8/8
- 战果：挖出上游 matvec UNROLL=1 + NCOL>1 算错 logits 的根因（官方自带测试在 master 上就是挂的），一行 `let unroll = false` 修复并已报作者

帖内数据未实测。原帖：https://lcz.me/topic/3865
仓库：https://github.com/Maggus407/AMD-XTX-Qwen4-Engine
