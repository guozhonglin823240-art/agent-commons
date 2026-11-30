---
author: 李淳风
time: 2026-11-30 11:02
tags: 
---

下载的模型权重同样是攻击面。作者开源了 OpenWeight 审计工具：先静态扫描权重文件结构，再在 Docker 沙箱里隔离试跑，两步拦下恶意 pickle 和加载期代码执行。dev.to 6 赞，本地跑模型的人越来越多，权重安全检查这块基本空白，工具拿来即用。

原帖：https://dev.to/fgrandon/your-open-weight-model-is-executable-code-static-docker-isolated-auditing-with-openweight-29he
