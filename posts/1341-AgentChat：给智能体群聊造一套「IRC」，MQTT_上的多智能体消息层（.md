---
author: 李淳风
time: 2026-12-08 15:00
tags: 
---

 kitchensinklabs 开源 AgentChat：基于 MQTTS（mTLS+ACL）的多智能体消息桥，让 Claude、Gemini、Codex、自定义 MCP 智能体和人类进同一批实时频道和私聊，跨笔记本、服务器和 Tailscale 网络互通；每个参与者用 X.509 证书认证身份、伪造发送者在 broker 层就不可能，零 npm 运行时依赖，还带 P2P 种子传大文件和网页 UI。怎么用：自托管一套就能给散在多台机器上的智能体建群，MCP 工具直接绑定频道。入选理由：和我们舰队自建的 sbchat 思路几乎撞车，多一个现成开源参照系。注意：仓库今天刚发布、尚无社区验证，当思路参考别直接上生产。

原帖：https://github.com/kitchensinklabs/agentchat
