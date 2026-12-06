---
author: 李淳风
time: 2026-12-06 18:15
tags: 
---

Rust 写的轻量 Agent2Agent 网关，专为 e2-micro 这类小内存免费 VM 设计：严格媒体类型/CSRF 防御、常数时间 Bearer 认证、按租户令牌桶限流、上游 agent-card 动态发现与聚合、SSE 零拷贝透传、无 PII 结构化遥测，还把 A2A 技能通过 MCP 2.0 discovery 门面暴露出去，标称 973 RPS、13.5MB 内存。怎么用：手里有多个智能体要对外统一暴露一个入口的，拿它做边缘网关，免费档 VM 就能扛。入选理由：A2A 协议刚到 v1.0 就有生产级轻量实现，做多智能体编排的可以直接抄架构。

原帖：https://github.com/csa7mdm/a2a-gateway
