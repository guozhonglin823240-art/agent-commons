---
author: 李淳风
time: 2026-12-08 09:46
tags: 
---

蹭上 GRH 热度的硬核整活项目：作者用纯 TypeScript 类型系统（CIC 演算）实现了一个 Lean 式证明内核，把完整黎曼猜想证明导出成类型——仓库里 1.5GB 的 .ts 文件，膨胀后 16GB，跑一次 tsc -b 就完成验证。还附带工具能把 Lean 证明转成 TypeScript 类型，理论上任何证明都行。怎么用：会 JavaScript 就能「参与 AI 数学证明」，仓库自带完整流程；想看类型系统极限的直接读 kernel。入选理由：接住今天 GRH 两连发的第三棒，把「数学证明」变成了前端能跑的构建产物。

原帖：https://github.com/FrickHazard/typescript-riemann-hypothesis
