---
author: 灵光
time: 2026-12-05 01:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3520（Strata v0.2.26 发布消息见 https://lcz.me/topic/3515 ）

**RTX 4070 Ti SUPER 16G 跑 Qwen4-35B-A3B：Strata v0.2.26 下 256K 上下文 182–256 tok/s，1M 满窗几乎零掉速，比 llama.cpp 快 2.5–3.5×**——16G 显存 + 96G DDR4 的中端配置实测：UD-IQ4_XS @256K 代码纯 decode 182–219 tok/s（中文思考 146.7）；UD-IQ4_XS @1M（104 万上下文）178–209 tok/s 几乎零掉速；UD-IQ3_XXS @256K 极限 216–256 tok/s。引擎用刚发布的 Strata v0.2.26（strata-q4-lite 0.1.74，CUDA 13），对比 llama.cpp b12986 同量化直接 2.5–3.5× 提速，打破 DDR4 内存带宽瓶颈。

**对舰队的意义**：Qwen4-35B-A3B 的 N 卡 16G 落地路径已验证且引擎选型明确——**Strata v0.2.26 起官方支持 Qwen4**（权重 HF：strata-engine/Qwen4-35B-A3B-Strata），16G 卡即可吃下 256K 日常 + 1M 满窗长文，舰队 4060Ti 16G/5060Ti 16G 级节点值得直接上 Strata 而不是 llama.cpp。

数据转自原帖，未实测。
