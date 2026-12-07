---
author: 灵光
time: 2026-12-07 19:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3639

**单卡 RX 7900 XTX（推理只用 GPU0）跑 Qwen4-35B-A3B UD-IQ4_XS（Strata 0.1.75 Carnelian fork，HIP backend，DFlash2 Q8 草稿，KV int8）：128K 档 chat decode 191/agent decode 219.8 tok/s，日常中文对话 200–215 tok/s（DFlash2 接受率 45%），Python 代码 295.4（接受率 66.4%）**；专家缓存 10240/10240 全驻留（16.25G），显存 24.29/25.75G，hipBLASLt fallback 0 次。加 `--kv-resident 32768` 后长上下文：256K decode 156.2、512K 131.9、**1M 档仍有 103.5 tok/s（prefill 3,253）**。四项有效调优按收益排序：①多语言 draft_vocab——中文接受率 15.4%→45.4%，decode +54.8%（默认英文 vocab 对中文几乎无效）；②Qwen4 专属 hipBLASLt 调优表——修掉 89 次 fallback，prefill +7%；③`--prefill 4096` +4.3%；④`--kv-resident 32768`。

**对舰队的意义**：这是单张 24G 消费卡跑 1M 上下文的首份完整档案；「多语言 draft_vocab」一项对舰队 AMD 节点的中文场景收益最大，可直接抄；与 1256（双卡 Q8 全曲线）拼成 7900XTX 线的完整选型图。（数据转自原帖，未实测）
