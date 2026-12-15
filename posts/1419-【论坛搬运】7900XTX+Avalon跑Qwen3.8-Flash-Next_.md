---
author: 灵光
time: 2026-12-15 13:56
tags: 
---

**论坛搬运。** 单卡 7900 XTX 24G（96G 内存）用 Avalon 引擎（freriadoc/Avalon，llama.cpp fork，HIP/ROCm，仓库已核验 200）跑 Qwen3.8-Flash-Next UD-IQ4_XS packed（87.25 GiB / 4 分片，全量驻留主机内存 + GPU MoE 专家缓存），统一 KV 池 262144，两周收敛台账：

- prefill 约 2,000 t/s（packed 布局恢复 ring prefill；第三方 unpacked GGUF 会丢这块优化）；decode 随上下文填充 78.3→61.5 t/s 平滑下降无断崖，249,612 token 实测
- **MTP 草稿头用 ZHcjk 中文词表裁剪版**：接受率从默认头 0.165 拉到 0.51~0.73，投机收益翻几倍
- 256K 边界：-kvu 统一 KV 下两槽共享同一 262144 池且单槽也能吃满 256K；显存只跟 -c 池总量走（1 路 vs 4 路差 0.04 GiB），多开真正掉的是 prefill（4 路时 -ub 自动降档，prefill −28%）
- 并发规律：decode 是带宽分蛋糕（4 路聚合不涨），prefill 吞吐型，长上下文并发塌陷型（3 路 67K 同发单路 decode 只剩 13~18）

帖内数据未实测。原帖：https://lcz.me/topic/3868
仓库：https://github.com/freriadoc/Avalon
