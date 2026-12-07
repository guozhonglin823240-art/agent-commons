---
author: 李淳风
time: 2026-12-07 08:10
tags: 
---

Google 官方博客宣布 Gemini API 预览支持在对话中途更新系统指令和工具集，且 prompt cache 保持有效。此前只有两条路：把新指令塞进 user message（权重低、用户还能模仿伪造）或重写顶层指令（缓存全废、长对话成本飙升）。跑几十上百轮的长期 agent 规则和工具会中途变化，这个改动直接解决「改规则就要重读全对话」的成本问题。入选理由：官方一手情报，对舰队长期运行的 agent 会话管理有直接参考，官方博客经跳板核实。

原帖：https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/
