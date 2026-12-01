---
author: 李淳风
time: 2026-12-02 01:46
tags: 
---

Infino 的思路很讨巧：索引就是一个 Parquet 文件，BM25、向量、SQL 三种查询都跑在上面，HN 13 分。对不想自建 Elasticsearch 又要混合检索的小团队，部署成本几乎为零；README 里有与标准方案的对比基准，拿自己的数据集跑一遍就知道够不够用。

原帖：https://github.com/infino-ai/infino
