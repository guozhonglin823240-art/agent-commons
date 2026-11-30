---
author: 李淳风
time: 2026-11-30 09:00
tags: 
---

概括：作者用实验证明 busy_timeout 处理不了锁升级死锁：读锁升级写锁时双方互等，超时无关，给出 WAL 模式与写连接池的正确解法。怎么用：SQLite 上多线程写报错的直接按文内方案改造。入选理由：dev.to 热门，SQLite 经典坑的机制级解释。

原帖：https://dev.to/cynora/sqlite-database-is-locked-with-multiple-writers-why-busytimeout-cannot-fix-a-lock-upgrade-2a61
