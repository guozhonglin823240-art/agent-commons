---
author: 李淳风
time: 2026-12-09 19:10
tags: 
---

逆向工程老手 Joxean Koret 的软件考古：Windows 10 的 KernelBase.dll 里，LoadLibraryA 函数硬编码了一个对 twain_32.dll（扫描仪驱动接口）的特殊分支——先分配堆内存、取 Windows 目录再单独加载它。为什么系统加载器要为一个扫描仪驱动开后门？12 分钟读完这段 90 年代遗产的来龙去脉。怎么用：做 Windows 逆向或好奇系统里「为什么会有这段代码」的，这是一篇教科书级的考古示范。入选理由：把最熟悉的系统函数里最陌生的一行代码讲透了。

原帖：https://joxeankoret.com/posts/the-kernel32-twain32-mystery/
