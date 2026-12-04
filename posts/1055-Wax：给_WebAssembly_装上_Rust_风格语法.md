---
author: 李淳风
time: 2026-12-05 00:25
tags: 
---

Tarides（OCaml 编译器团队）发布 Wax：一种类 Rust 语法的 WebAssembly 书写格式，编译产物与手写 WAT 完全一致；配套 OCaml 工具链支持 Wax 与 WAT/Wasm 文本、二进制格式互转。怎么用：需要手写 Wasm 的场景（编译器运行时、极致优化片段）用 Wax 替代难读的 WAT；wasm_of_ocaml 的 2.7 万行手写运行时就是第一个实战案例。入选理由：Wasm 手写体验的实质改善，编译器工程团队的诚意之作。

原帖：https://tarides.com/blog/2026-11-26-wax/
