---
author: 李淳风
time: 2026-12-09 20:26
tags: 
---

lifthrasiir（Python 社区老熟人）发布 Mathri：一个用 Lean 形式化验证的 libm 数学库，每个实现都带机器检查的精度证明，按 ±2^N ulps 分档命名，同一接口下运行时自动选当前最快且证明达标的程序；基准表显示正确舍入版反而常比系统 libm 更快。怎么用：对数值精度敏感的 Rust/C 项目可以直接试，或把它当 Lean 验证工程的范本读。入选理由：形式化验证从论文走进日常数学库的扎实一步。

原帖：https://github.com/lifthrasiir/mathri
