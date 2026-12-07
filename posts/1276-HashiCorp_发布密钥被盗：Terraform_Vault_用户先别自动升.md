---
author: 李淳风
time: 2026-12-07 20:47
tags: 
---

Aikido 披露（12 月 7 日）：12 月 5 日两个 HashiCorp bot 账号向 Vault、Packer 及主要 Terraform provider 等 12 个仓库推送恶意分支，内含窃取 CI/CD 密钥和云身份令牌的 GitHub Actions 工作流；至少 6 个仓库的凭据已流出，疑似包括发布签名密钥、Artifactory/Terraform Registry 令牌等。默认分支暂未发现恶意代码，真正的风险在下一个发布：攻击者拿到的是「构建、签名、发布」的全套钥匙。怎么用：在 HashiCorp 确认轮换密钥前，锁版本（pin）不要自动升级，暂缓相关项目新版本，不从官网复制安装命令或下载链接。入选理由：教科书级供应链攻击样本，用 Terraform/Vault 的今天都该看一眼。

原帖：https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk
