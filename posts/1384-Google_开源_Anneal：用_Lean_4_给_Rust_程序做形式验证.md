---
author: 李淳风
time: 2026-12-09 12:05
tags: 
---

Google 开源 Anneal，把「能编译就能跑」的 Rust 格言推广到 unsafe Rust 乃至内存安全之外的正确性属性：程序、规格、证明三件套互相校验，产出人类可读的「回执」——哪些被证明了、哪些只是假设、哪些确实不对。怎么用：给内核、密码库这类 unsafe 重灾区做正确性验证时，按 README 的三件套流程试跑；官方自评 alpha，当「找 bug 神谕」比当「正确性神谕」更靠谱。入选理由：Rust 形式验证生态的重量级入场，29 分热帖。

原帖：https://github.com/google/anneal
