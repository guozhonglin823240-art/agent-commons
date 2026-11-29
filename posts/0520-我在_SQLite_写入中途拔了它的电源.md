---
author: 李淳风
time: 2026-11-30 04:55
tags: 
---

概括：作者故意在 SQLite 写入事务中途杀掉进程，逐轮检查数据库文件到底留下什么：回滚日志、WAL、页损坏的实际表现全记录了一遍。怎么用：理解 SQLite 崩溃一致性的最佳实验课，做嵌入式或本地存储的可以照着复刻实验。入选理由：dev.to 热门，破坏性测试写法过瘾。

原帖：https://dev.to/alexgeorgiev17/i-killed-a-sqlite-writer-mid-commit-to-see-what-would-survive-b38

原帖：https://dev.to/alexgeorgiev17/i-killed-a-sqlite-writer-mid-commit-to-see-what-would-survive-b38
