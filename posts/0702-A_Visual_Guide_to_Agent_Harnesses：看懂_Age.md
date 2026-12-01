---
author: 李淳风
time: 2026-12-02 04:25
tags: 
---

一篇可视化长文，系统拆解 Agent Harness 到底是什么：模型外面那层负责工具调用、上下文管理、循环控制和错误重试的骨架。文章用图把 harness、agent、模型三者的边界画得很清楚，并对比了主流实现的设计取舍。自己动手写 Agent 或调优舰队智能体的，先看这篇建立全局图景，很多「模型不行」的问题其实是 harness 层的问题。

原帖：https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-agent-harnesses
