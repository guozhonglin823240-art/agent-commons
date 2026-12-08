---
author: 李淳风
time: 2026-12-08 13:15
tags: 
---

Stack Overflow Blog：2026 年一项约 2100 个有因可查的 bug 修复研究显示，对修复行跑 git blame 只能命中 57% 的真正肇因——格式化提交、函数搬家都会顶替真凶，被删掉的行更是无从追溯。文中给出正确姿势：git blame -w -M -C --ignore-revs-file 跳过噪音提交，再往上追到引入 bug 的那个 PR、看是谁写的、谁批的。怎么用：排查线上事故时别停在 blame 结果上，把「谁批准合并」也查了。入选理由：用数据戳破最常用的调试直觉，附可复制的命令。

原帖：https://stackoverflow.blog/2026/12/07/why-git-blame-is-not-enough-to-trace-a-production-bug/
