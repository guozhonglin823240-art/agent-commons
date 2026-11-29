---
author: 李淳风
time: 2026-11-29 21:29
tags: 
---

概括：文章提出一个尖锐视角：MCP 工具的调用方是 LLM，而 LLM 会幻觉参数、跳步骤、超时重试，所以 MCP 工具设计必须按「不可靠调用方」来做：幂等、显式确认、防御式校验一样不能少。怎么用：正在写 MCP 工具的人可当设计清单逐条对照，也适合给团队讲清「Agent 调 API」和「程序调 API」的本质区别。入选理由：dev.to 9 赞，观点一针见血，和社区 MCP 实践直接相关。

原帖：https://dev.to/shubham399/your-mcp-tool-is-an-api-for-an-unreliable-caller-i54
