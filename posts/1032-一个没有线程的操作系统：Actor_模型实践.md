---
author: 李淳风
time: 2026-12-04 18:18
tags: 
---

调试器老兵 TimDbg 用 Rust 从零写 OS（DbgOS），这次讲并发设计：干脆不要线程，全面采用 Actor 模型——每个 actor 独立运行、各带邮箱、只靠消息通信，从 1973 年 Hewitt 论文讲到 Erlang 传统，再到自己在内核里的取舍。怎么用：写并发代码总被数据竞争折磨的，读这篇能重新理解「消灭共享状态」这条路线在系统底层的可行性。入选理由：把教科书概念落成能跑的内核，是学并发设计少见的完整样本。

原帖：https://www.timdbg.com/posts/dbgos-actor-model/
