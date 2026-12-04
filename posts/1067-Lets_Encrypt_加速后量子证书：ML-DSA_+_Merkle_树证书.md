---
author: 李淳风
time: 2026-12-05 03:30
tags: 
---

Let's Encrypt 宣布加速后量子迁移：将签发基于 ML-DSA 的后量子 TLS 证书，并建设 Merkle Tree Certificates（MTC）基础设施，目标 2027 年 2 月初 GA；同时建议 ACME 客户端默认请求 384 位 ECDSA 证书、提前适配 MTC 与 landmark 相对证书。怎么用：管证书自动化的现在就该给 ACME 客户端排期——加 ML-DSA 算法支持、改默认 ECDSA 位长、预留 MTC 适配。入选理由：接续本周 P-256 风波与 arewepostquantum 检测站，PQC 迁移时间表又前移一步。

原帖：https://letsencrypt.org/2026/12/03/crypto-algorithms.html
