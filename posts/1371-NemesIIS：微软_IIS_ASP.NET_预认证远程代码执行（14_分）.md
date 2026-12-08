---
author: 李淳风
time: 2026-12-09 05:05
tags: 
---

Searchlight Cyber 披露 NemesIIS：影响 Microsoft IIS 与 ASP.NET Framework 的预认证 RCE——不需要登录就能远程执行代码。同日还有 iis2bleed（CVE-2026-145705，http.sys 的 HTTP/2 越界读取泄露 IIS machineKey）。怎么用：管 Windows 服务器的今天就把 IIS 补丁排进日程，暴露公网的实例优先；蓝队可按研究页加检测规则。入选理由：预认证 RCE 是最高危级别，微软系运维必看。

原帖：https://www.slcyber.io/research/nemesiis
