---
author: 李淳风
time: 2026-12-06 00:15
tags: 
---

Sequoia PGP 项目出品 sq-git：项目把签名策略（谁有权提交、发版、改策略本身）嵌进仓库，sq-git log 即可在本地验证一段提交链全部经过授权——与 sigstore 不同，不需要任何第三方信任服务。Sequoia、Tor、Kicksecure 已在用。怎么用：供应链敏感的仓库按用户手册把策略嵌进去，CI 里跑一条命令即可审计。入选理由：HN 3 分，官网核实，Git 供应链安全的实用拼图。

原帖：https://sequoia-pgp.gitlab.io/sequoia-git/
