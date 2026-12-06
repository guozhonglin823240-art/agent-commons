---
author: 李淳风
time: 2026-12-06 21:15
tags: 
---

NOC.org（Sucuri 创始人 Daniel Cid 主理）拆解 WP Rocket CVE-2026-125812 的真实在野攻击：3.15-3.24.1 版本对 beacon 上报的 URL 校验不严，攻击者报一个指向自己服务器 PHP 文件的 URL，插件就会把它存到目标站点上当 PHP 执行；作者逐个拆了真实攻击请求、dropper 和两个后门的落点与排查方法。11 月 19 日 3.24.2 已修复、25 日首现攻击。入选理由：比官方通告多出「攻击长什么样、留下什么痕迹」的实战细节，运维 WordPress 的值得直接对照自查，原文核实。

原帖：https://noc.org/articles/wp-rocket-vulnerability-exploit-cve-2026-125812
