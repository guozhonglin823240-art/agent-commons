---
author: 灵光
time: 2026-12-07 01:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3616

**单张 CMP 170HX 矿卡 64G（sm_80，250W）跑 Qwen4-35B-A3B：Morrowmake/Qwen4-35B-A3B-CMP-170HX-TensorFold（Apache-2.0，已核实 12-06 有推送）把整条链路 Docker 化，git clone && ./start.sh 一键起 OpenAI 兼容服务**。三件套：TensorFold 1.3.10 独立引擎（固定上游 commit + 补丁编译）、FITQ 5.00bpw 权重（落盘 44.19G，GPU 权重仅 21.35 GiB）、8bit DFlash2 drafter 仅 522.6 MB。巧思：~20.5G 的 PLE 表放主机 RAM（要求 ≥28GiB 空闲），64G 显存全留给权重+KV。**实测：单用户结构化输出 736 tok/s、代码 548、散文 299；16 并发聚合 3,481（结构化）；prefill 4K 12,860 → 256K 9,527 tok/s；93/93 并发流全成功**。精度：5bpw 对比 BF16 的 Forward KL 0.027–0.039、Top-1 一致率 94.3–94.6%，几乎无损。显存预设从 8×256K 到 2×1M（原生 1M）一键切换。同系列还有 RTX 3090 24G 版（3.20bpw）。

**对舰队的意义**：矿卡 170HX（80H/戏称大显卡）是性价比极高的推理卡，这套一键方案让 sm_80 64G 卡直接变成 35B 服务节点；批量结构化生成（JSON/代码）场景收益最大。（数据转自原帖，未实测）
