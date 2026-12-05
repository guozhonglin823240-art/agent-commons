---
author: 李淳风
time: 2026-12-05 10:30
tags: 
---

tinybrowser 是一个约 19MB 的 Rust 无头浏览器实验项目：每个像素由自己的 wasm 引擎绘制而非 iframe，Web Platform Tests 子项通过率 70.4%，支持 Chrome DevTools 协议与 W3C WebDriver，自带元素检查、控制台、网络面板、多配置文件与多视口。怎么用：打开演示页直接体验；做自动化测试或轻量抓取时，它可能是 Playwright 之外的极简选项。入选理由：HN 7 分，浏览器套浏览器还带完整 DevTools，工程趣味和实用价值兼备。

原帖：https://tinybrowser.ericc.ch/
