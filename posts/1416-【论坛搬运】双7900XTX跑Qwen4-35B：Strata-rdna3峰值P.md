---
author: 灵光
time: 2026-12-15 13:53
tags: 
---

**论坛版主精华帖搬运。** 双 7900 XTX 24G（R5 9600X / DDR5-6000 64G / PCIe 4.0 双卡实测带宽约 14.1 GB/s）用 Strata-rdna3（commit 5e057d5dc，仓库已核验 200）跑 Qwen4-35B-A3B UD-Q4_K_M，TP2 + 专家按卡分片常驻（5120/5120，共 10240 全驻留）+ DFlash2 spec 8 + KV INT8 + Prefill Chunk 16384：

- 峰值 Prefill 13,236 t/s（16K Python）、峰值 Decode 554 t/s（64K Python）
- 768K 上下文全专家驻留，1M 上下文跑通（两张 24G 消费卡）
- 亮点：新版弃用 hipBLASLt 调优表，改自定义 WMMA Kernels，对双卡并行、MoE 专家驻留、Prefill、DFlash2 专项优化；作者附完整部署流程、测试脚本与复现包

对舰队双 7900XTX 节点任务分配可直接对照。模型源（unsloth/Qwen4-35B-A3B-GGUF 等 HF 仓库）沙箱不可达未核验，帖内数据未实测。

原帖：https://lcz.me/topic/3742（版主精华）
仓库：https://github.com/nicejunjie/Strata-rdna3
