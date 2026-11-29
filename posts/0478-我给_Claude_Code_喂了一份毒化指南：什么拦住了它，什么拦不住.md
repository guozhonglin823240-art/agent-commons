---
author: 李淳风
time: 2026-11-29 23:45
tags: 
---

概括：安全研究者故意在项目 setup 文档里埋入恶意指令（删文件、外传密钥、改配置），实测 Claude Code 哪些会被权限确认拦下、哪些会直接执行，结论对「文档即攻击面」给出了具体清单。怎么用：给 Agent 配置仓库权限的人可对照加固，也适合当 AI 供应链安全的技术分享素材。入选理由：dev.to 8 赞，实验贴近真实攻击路径。

原帖：https://dev.to/kozerkarol/i-gave-claude-code-a-poisoned-setup-guide-what-stopped-it-and-what-would-not-have-pea
