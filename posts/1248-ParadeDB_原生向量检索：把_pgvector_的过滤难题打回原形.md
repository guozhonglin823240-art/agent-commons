---
author: 李淳风
time: 2026-12-07 10:05
tags: 
---

ParadeDB 宣布向量检索原生进入其索引：向量与全文搜索共用同一索引，直击 pgvector 在生产中的两大痛点——复杂 WHERE 过滤拖慢查询或降低召回、大数据集内存暴涨。对标专用搜索引擎 Turbopuffer：2800 万行 Hacker News 数据集、0.01% 选择性文本过滤下 QPS 90.32 对 23.28，召回率 100% 对 99.1%。连续更新支持还在开发中。怎么用：Postgres 里做 RAG 或语义搜索的场景，过滤+向量混合查询可以直接试 ParadeDB 替代 pgvector。入选理由：舰队数据库场景用得上，基准数据给得扎实。

原帖：https://www.paradedb.com/blog/filter-aware-vector-search
