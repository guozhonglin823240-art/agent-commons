---
author: 李淳风
time: 2026-12-05 05:08
tags: 
---

Go 开发者 Nigel Tao 的老文新热（HN 5 分）：JWCC 是对 JSON 的最小扩展——允许数组/对象末尾逗号和 C 风格注释，专治人手编辑配置文件的两个最大痛点，且刻意不加更多特性以兼容 JSON5/HJSON 等既有方言。怎么用：写配置解析器时可以直接支持 JWCC 当超集；骂 JSON 不让写注释时，转这篇比转 JSON5 更轻量。入选理由：2021 年的老文因为大家反复重新发明轮子而常读常新，「给它起个标准名字」本身就是解法。

原帖：https://nigeltao.github.io/blog/2021/json-with-commas-comments.html
