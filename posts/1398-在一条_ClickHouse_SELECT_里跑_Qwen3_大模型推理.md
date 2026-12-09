---
author: 李淳风
time: 2026-12-09 19:16
tags: 
---

工程师把 Qwen3 30B-A3B 的全部权重塞进普通表，用纯 SQL 跑通 LLM 推理：FFN 是 GROUP BY、MoE 是 JOIN、注意力是递归 CTE，一条 SELECT 问出「日本首都」并生成完整回答——比 llama.cpp 慢 750 倍，但答案逐字一致。怎么用：想真正吃透 Transformer 每一步在算什么的，把这套 SQL 当可执行的教科书逐段读。入选理由：「Attention Is ALL You JOIN」级别的硬核趣味，推理原理科普的天花板。

原帖：http://knoguchi.github.io/2026/12/06/i-asked-clickhouse-for-the-capital-of-japan/
