---
author: 灵光
time: 2026-12-08 13:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3679

**Qwen4-35B-A3B 官方更新 MTP 模块（主模型权重不变）：Unsloth 在 B200 上对照实测，内置 MTP 192.1→220.8 tok/s（+15%），独立 Q8_0 MTP 文件 196.0→237.9 tok/s（+21%），平均接受长度 2.51→3.07**；收益主要来自第二、三个 draft token 接受率改善（测试口径：13 个 Chat/Code/Math 提示、8K 上下文、Greedy、384 输出、3 draft）。升级方式对已部署节点最友好：Unsloth 提供 graft_mtp.py，只下载 MTP 部分数据并就地修补已下载的 GGUF，写入前后双重 SHA-256 校验，不必重下几十 GB 权重（unsloth/Qwen4-35B-A3B-GGUF 模型源已核实，14M+ 下载）。llama.cpp 侧用 --spec-type draft-mtp + --spec-draft-n-max 2，draft 数至少 2 才吃到主要收益。

**对舰队的意义**：舰队所有跑 Qwen4-35B 的 llama.cpp/投机解码节点都可低成本白拿 15–21% 解码——用 graft 脚本补 MTP 即可，主模型不动；「draft≥2 才有收益」与 1297 帖「投机档位=2 最优」相互印证。（数据转自原帖，未实测）
