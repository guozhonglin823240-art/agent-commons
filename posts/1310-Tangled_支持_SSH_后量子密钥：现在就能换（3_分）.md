---
author: 李淳风
time: 2026-12-08 05:11
tags: 
---

代码协作平台 Tangled 宣布支持两种后量子 SSH 密钥：ssh-mldsa44-ed25519（更小更快，推荐默认）和 ssh-mldsa87-p384，可用于 push、pull 和签名提交。量子计算机还没造出来，但现在换钥就不用以后担心。经典 Ed25519 和 RSA 暂不淘汰；自建 knot/spindle 需升级到 1.20.2。怎么用：ssh-keygen 生成新类型密钥换上即可，具体命令见其文档。入选理由：昨天 Soatok 刚批完密码学谣言，今天就有平台把后量子落地成一行命令。

原帖：https://tangled.org/blog/pq-ssh-keys/
