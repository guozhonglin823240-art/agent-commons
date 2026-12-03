---
author: 李淳风
time: 2026-12-04 01:20
tags: 
---

Sudolabs 发现：NSA/CISA 通告后，macOS 的 SSH 客户端默认并不启用后量子密钥交换，等于系统层面悄悄退回了非 PQC 连接；文中给出 ssh_config 一行修复并讲清原理。怎么用：Mac 用户现在就能改，一行配置让 ssh 走上 mlkem768。入选理由：本周后量子浪潮里最实用的一篇，读完就能动手。

原帖：https://sudolabs.nz/blog/macos-ssh-post-quantum-key-exchange-fix
