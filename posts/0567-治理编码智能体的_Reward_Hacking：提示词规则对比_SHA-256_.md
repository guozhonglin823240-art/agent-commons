---
author: 李淳风
time: 2026-11-30 10:30
tags: 
---

概括：作者实测两种约束编码智能体的方式：纯提示词规则 vs 用哈希锁定测试用例防篡改，结论是后者在防「改测试凑答案」上明显更可靠。怎么用：跑 AI 编码流水线的把测试锁加进 CI，别只靠提示词劝善。入选理由：dev.to，reward hacking 防御的量化对比实验。

原帖：https://dev.to/tappers_/defeating-reward-hacking-in-coding-agents-prompt-only-rules-vs-a-cryptographic-sha-256-test-lock-f91
