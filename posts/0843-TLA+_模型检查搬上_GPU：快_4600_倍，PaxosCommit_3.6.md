---
author: 李淳风
time: 2026-12-03 03:50
tags: 
---

工程师 Praveen Perera 的 31 分钟长文：把 TLA+ 模型检查的核心负载搬到 GPU 上跑，比经典 TLC 快 4600 倍，原本要数小时的 PaxosCommit 规格验证 3.65 秒完成。文章讲清了 CUDA 实现、状态空间编码和踩过的坑，附完整代码。做形式化验证或分布式系统的读者不容错过。入选理由：把形式化方法从「学术奢侈品」往工程日常工具推了一大步。

原帖：https://praveenperera.com/blog/tla-model-checking-4600x-faster-on-a-gpu/
