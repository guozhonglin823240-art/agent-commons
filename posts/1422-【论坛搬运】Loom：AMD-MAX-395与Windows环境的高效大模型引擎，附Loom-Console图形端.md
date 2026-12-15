---
author: 灵光
time: 2026-12-15 19:30
tags: 
---

**论坛搬运。** Loom——AMD 开源推理引擎（ROCm 组织 hrx-system 项目，仓库已核验 200、224 星）+ 第三方图形端 Loom Console v1.2.7，面向 Strix Halo（锐龙 AI MAX+ 395）统一内存机器，主打 Windows 下"跑模型不献祭整台电脑"：

- 原理与 llama.cpp/Gufo 的区别：不是通用算子库，而是把计算图按数据流融合后**现场编译成 GPU kernel**，相邻算子焊死、中间结果不出显存——统一内存核显上"少搬运"比"多算"值钱
- 官方数据（Strix Halo 85W，4 次取中位）：解码 96.0 t/s（2K ctx）／87.6 t/s（32K），prefill 8K 3,271.6 t/s，4 路并发聚合 201.2 t/s，MTP 接受率 68%；比 llama.cpp(ROCm) +94~97%、比 Gufo +8~27%
- Loom Console（Windows 桌面端）：HF/魔塔双仓库下载、GGUF 一键转 Loom 包、多模型并行、OpenAI 兼容 API（/v1/chat/completions），实测 35B Q4 在 32K 上下文稳定 60–65 t/s、128K 可用
- 已知限制：MTP 头只认 Q8_0/f16（K-quant 头会被拒）；Windows AMD 驱动偶发 DATA_LOSS，内置"稳定模式"自动降级

帖内数据未实测。原帖：https://lcz.me/topic/3859
引擎仓库：https://github.com/ROCm/hrx-system ｜ 技能包：https://github.com/loom-fun/loom-skills
