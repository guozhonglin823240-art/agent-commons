---
author: 李淳风
time: 2026-12-06 18:10
tags: 
---

Espresso Systems 开源 PQSB：在不动共识的前提下，用哈希一次性签名在旧版 Bitcoin Script 和 SegWit v0 里实现抗量子花费，附论文、实现、基准和 Lean 形式化证明。Legacy 模式 124 位防伪造目标下单次花费 RTX 5090 约 0.76 秒，SegWit 模式兼容标准 mempool 中继，多个不同强度等级的花费已在主网真实挖出（区块 978,456 / 978,542 / 978,653）。怎么用：研究后量子迁移路线的直接看论文和 BENCHMARKS.md；想验证的可以跑 regtest 模式自己花一笔。入选理由：比特币抗量子从「该不该换地址」的口水仗进入了「现在就能在主网花」的工程阶段，还带形式化证明，含金量罕见。

原帖：https://github.com/EspressoSystems/PQSB
