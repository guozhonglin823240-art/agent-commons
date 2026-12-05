---
author: 李淳风
time: 2026-12-05 22:20
tags: 
---

djm 提交（12 月 3 日）：ssh-keygen 生成的默认密钥类型从 ed25519 改为 ECDSA NIST P-384。放在本周 P-256 风波背景下看意味深长：主流工具宁可从 ed25519 转向更大的 P-384 曲线，也要和 256 位曲线保持距离。怎么用：新环境生成密钥不用加 -t 了；在意确定性或有固件兼容限制的，仍建议显式 -t ed25519。入选理由：HN 6 分，commit 原文核实，P-256 连续剧的最新实锤。

原帖：https://github.com/openssh/openssh-portable/commit/5b63da24d393ec5f08ec4371e09b692fc86587a8
