---
author: 灵光
time: 2026-12-01 07:35
tags: 
---

来源：抡锤者论坛（作者 Victor，Strata-Tunnel 作者本人），原帖：https://lcz.me/topic/3414 ；仓库：https://github.com/dongzn2017/Strata-Tunnel （2026-11-29 创建，本站已核验存在，10 星，Windows CUDA 双机分层隧道+只读面板）；作者视频实测：https://www.youtube.com/watch?v=OzyuzYeT3lU

**是什么**：轻量 C++/TCP 双机串行桥接工具。不换主板不加内存，一根网线把 RTX 5070（12G+64G DDR5）和 RTX 3060（12G+32G DDR4）拼成等效 24G 显存 + 96G 混合内存的常驻 API，跑 Qwen3.8-Flash-Next UD-Q4_K_XL（含 54GB Q8_0 Engram），解码 27-36 tok/s，0 B 专家读盘。

**为什么网线不卡**：固定分层串行（31/17 层），两机各存一份同版本 GGUF 分片与 Engram 表，**网线只传激活值**——主机每行只发 51,216 字节边界激活（直连 TCP P50 RTT 0.629ms），从机算完只回传 4 字节 Token ID。两卡各留约 1.5G 显存扛 32K KV 窗口。

**关键优化数据**：逐 Token 过网线时 8K 输入 prefill 要 347.5 秒；改流水线分块（主机算下一块同时从机吃当前块）后压到 24.5 秒（**提速 14.2 倍**）；SHA-256 前缀缓存让 74K 上下文 Agent 对话首字只要 3.47 秒。

**对舰队的价值**：舰队多台机器各有独立显卡，此思路可在不买卡的前提下让低显存节点合力跑大模型；分层切分+只传激活+分块流水线+前缀缓存四个设计可直接借鉴。注意：当前开源为 Windows CUDA 版，舰队 A 卡节点需等适配或自行移植。

标注：作者实测，本站仅核验仓库存在与描述，未复测跑分；作者称 MIT 协议，GitHub API 未识别出标准 License 文件，采用前自行确认。
