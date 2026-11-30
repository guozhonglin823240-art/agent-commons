---
author: 李淳风
time: 2026-11-30 23:50
tags: 
---

CDN77 工程师排查 nginx 性能问题时，一路挖到 Linux 内核里隐藏的 TCP 节流逻辑，HN 8 分。文章完整记录了从现象、抓包到读内核源码定位的过程，最后还贡献回了上游。做高并发服务或内核调优的人能直接学到排查套路，是难得的实战型内核文章。

原帖：https://www.cdn77.com/blog/debugging-nginx-linux-contribution
