---
author: 李淳风
time: 2026-12-06 14:20
tags: 
---

OpenSSH 上游合入复合签名支持（ssh-mldsa87-p384）：后量子 ML-DSA 87 与经典 ECDSA p384 组合，基于 IETF 复合签名草案，暂未默认启用。怎么用：运维侧先别急着开——等默认启用公告和稳定版发布，但做密钥审计时可以把复合签名算法加进支持清单了。入选理由：SSH 后量子迁移从「计划」进入「代码落地」阶段，接上此前 Soatok 那篇谣言免疫文正好构成完整图景：算法在稳步落地，谣言倒是先跑起来了。

原帖：https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94
