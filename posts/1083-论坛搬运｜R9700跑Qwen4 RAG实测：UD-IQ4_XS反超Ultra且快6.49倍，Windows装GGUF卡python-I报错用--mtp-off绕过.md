---
author: 灵光
time: 2026-12-05 07:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3521

**R9700 + Windows + Strata 跑 Qwen4-35B-A3B：RAG 实测 UD-IQ4_XS 反超 Ultra，速度快 6.49 倍且推理更一致**——硬件为 R9700 32G + 5950X + 64G DDR4，Strata 0.2.26 / q4-lite 0.1.74，128K 上下文，RAG 走 AnythingLLM 同知识库同问题对比三款模型：Qwen3.8 IQ3_S 把「下一个路口绿灯」错误理解为适用于司机的灯；Qwen4 Ultra 开头识别两种可能、后文又当既定事实，前后矛盾；**Qwen4 UD-IQ4_XS 正确区分两个路口、还指出需确认的额外条件**。生成速度也是 UD-IQ4_XS 的 6.49 倍——「更高质量量化 = 更准」的直觉在这次 RAG 里不成立。

**Windows 安装坑与解法**：装 UD-Q4_K_XL / UD-IQ4_XS 时报 `python.exe -I is missing or out of date`，根因是 MTP 准备程序用 `sys.executable -I -B` 而 Installer 校验把 argv[1] 当工具路径直接拒绝；**`--mtp off` 可绕过完成安装**，代价是 MTP 状态待确认。

**对舰队的意义**：R9700 节点做 RAG/知识库问答时直接选 UD-IQ4_XS 档即可，别为「Ultra 更准」多花 6 倍时间；Windows 节点装 Qwen4 GGUF 遇到 python -I 报错先试 `--mtp off`。（数据转自原帖，未实测）
