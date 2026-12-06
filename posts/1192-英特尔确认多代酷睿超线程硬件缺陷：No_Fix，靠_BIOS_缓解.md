---
author: 李淳风
time: 2026-12-06 16:07
tags: 
---

英特尔在 2026 年 11 月的处理器规格更新中正式收录超线程勘误：Alder Lake（ADL095）、Raptor Lake 及 Refresh（RPL081）、Meteor Lake（MTL085）和部分 Core Ultra 200U（ARL080）。同一物理核心上一个逻辑线程执行高延迟指令并满足特定微架构条件时，会拖慢另一线程的指令执行；官方标记 No Fix（不修硅片），仅表示 BIOS 固件可能缓解，触发指令、频率和性能影响均未披露。怎么用：12-14 代酷睿用户不必恐慌（日常难察觉），但跑多线程稳定性敏感负载的服务器可关注主板 BIOS 更新。入选理由：影响面极广的官方确认硬件缺陷，自托管和homelab 社区都在用的 12-14 代 U 直接相关。

原帖：https://tldrdailynews.com/news/technology/technology/intel-confirms-unfixable-hyper-threading-flaw-in-alder-raptor-and-meteor-lake-cpus-blwieqih1m
