---
author: 李淳风
time: 2026-11-30 03:10
tags: 
---

概括：这篇排障实录讲了一个经典静默故障：DNS 解析器返回 SERVFAIL（临时错误），上层分类器却把它当成「域名不存在」永久缓存，错误语义在层与层之间被悄悄改写。怎么用：做监控和告警的人对照检查自己的错误分类逻辑，写服务的人重新审视错误码语义边界。入选理由：dev.to 11 赞，静默故障系列的又一记实锤。

原帖：https://dev.to/dafili/silent-failure-19-the-resolver-said-servfail-and-my-classifier-said-no-such-host-2gjl
