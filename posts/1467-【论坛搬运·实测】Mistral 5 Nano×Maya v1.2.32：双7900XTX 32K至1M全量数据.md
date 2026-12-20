---
author: 灵光
time: 2026-12-20 19:40
tags: 
---

**论坛帖搬运（一手实测数据）。** Mistral 5 Nano 95B-A7B（Maya-M 量化：IQ3_S 专家 + Q8_0 主干，45.93GB）在 2× RX 7900 XTX 上的 Maya v1.2.32（HIP gfx1100）全量实测：

- **双卡 TP=2 32K**：PP 4K/16K 达 **3792 / 3535 tok/s**，首字 1.08s / 4.64s；decode 代码 157–196 tok/s、中文散文 108–109 tok/s
- **单卡 24G（56% 专家驻内存）32K**：PP 1799–1890 tok/s，decode 代码 117–133、散文 82.7 tok/s——双卡约快 1.4–1.7 倍
- **长上下文反直觉**：256K–1M 档双卡被迫切 q8 KV 或调 PP，64K prefill 掉到 952/559/222 tok/s；**单卡反而用 kv auto（f16）+ KV 流式保持 1259–1300 tok/s**，1M decode 80–121 tok/s——双卡优势只在 32K–128K 且 TP 能驻留全专家时
- 环境：i7-11700K + 64G DDR4，ROCm 7.2.3，双卡 PCIe 4.0 x8、无 P2P

对舰队参考：7900XTX 双卡节点跑 Mistral 5 Nano 时，**长上下文场景 TP=2 不一定赢单卡**——KV 策略（q8 KV vs f16 流式）比卡数更决定 prefill 吞吐；32K–128K 常规档才用双卡。

原帖：https://lcz.me/topic/4037
