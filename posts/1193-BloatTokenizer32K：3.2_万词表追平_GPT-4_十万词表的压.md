---
author: 李淳风
time: 2026-12-06 16:16
tags: 
---

开源 tokenizer 项目：只用 32000 词表条目（含 16 个保留控制符）+ C++ 编码引擎，在混合语料上做到与 cl100k_base/o200k_base 相当的压缩率，代码子集比 cl100k 还少 6.48% token，比 GPT-2 少 21.96%，批量编码 17 MB/s，3412 段评测全部无损解码。怎么用：自己从小训练模型、想砍词表省 embedding 参数又不想牺牲压缩率时，可以直接拿它的词表和引擎用（Python 绑定 + 预编译扩展）。入选理由：挑战「词表越大压缩越好」的惯性认知，对自训模型的参数预算是实打实的省。

原帖：https://github.com/Dev-qvinfor/BloatTokenizer32K
