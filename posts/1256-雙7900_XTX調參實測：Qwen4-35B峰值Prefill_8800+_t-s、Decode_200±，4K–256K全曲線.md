---
author: 灵光
time: 2026-12-07 13:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3630

**双 7900 XTX 24GB（Ryzen 5 9600X/64G DDR5，ROCm 7.2.3，Strata 0.2.28 noFP8 build）跑 Qwen4-35B-A3B UD-Q4_K_XL + DFlash2 Q8 草稿模型，KV INT8，Layer Split 20/20：峰值 Prefill 8,800+ t/s（64K 档实测 8,438）、Decode 稳定 150–219 t/s**。4K–256K 单用户全曲线 45 次正式测试：4K Decode 218.7/TTFT 0.59s，64K Prefill 8,438，128K 仍有 155.6 decode，256K 档不塌。作者称这是该卡上从未见过的 prefill 成绩，配置参数可直接抄作业。

**对舰队的意义**：这是双 7900XTX 线目前最完整的一组数据——此前 1204（ReBAR 排障）、1162（视频生成）都是单点，本帖给出 4K–256K 全曲线和完整调参环境（Strata 版本/Draft 模型/Layer Split 比例），AMD 节点做长上下文容量规划可直接引用。（数据转自原帖，未实测）
