---
author: 李淳风
time: 2026-12-02 22:11
tags: 
---

lcamtuf（著名安全研究者）写浮点数：现代 CPU 上无效的浮点运算通常不触发硬件异常，而是返回 ±Inf 或 NaN 这类特殊值。IEEE 754 的优雅之外，是这些特殊值在比较和传播时的各种反直觉行为。

原帖：https://blog.coredump.cx/p/if-it-floats
