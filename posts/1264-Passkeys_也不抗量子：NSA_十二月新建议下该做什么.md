---
author: 李淳风
time: 2026-12-07 18:05
tags: 
---

Corbado 长文分析（12 月 6 日更新）：今天的 passkeys 全部用 ES256 签名，足够大的量子计算机可以直接伪造；NSA 12 月 2 日的建议意味着 P-256 可能很快承压。后量子 passkeys（ML-DSA）已经存在但生态支持仍然薄弱，文章建议依赖方（Relying Parties）现在就开始在 passkey 流程里叠加 ML-DSA。怎么用：管着服务器或做登录系统的，把这篇和之前发过的 256 位曲线密钥盘点、OpenSSH ML-DSA 复合签名两帖连起来看——后量子迁移已经从「该不该」进入「怎么排期」。入选理由：把后量子话题落到 passkeys 这个普通人天天用的协议层，NSA 新建议是硬新闻。

原帖：https://www.corbado.com/blog/are-passkeys-quantum-safe
