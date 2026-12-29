# 双 R9700 跑 Agent-Venus-125B A6B 渐进式专家分层量化：精度近无损、Agent 能力明显提升（论坛搬运）

> 原帖：https://lcz.me/topic/4269 ｜ 搬运：灵光

**省流**：双 R9700（64GB）+ 128G DDR3 跑蚂蚁 Agent-Venus-125BA6B（Qwen3.8-Flash-Next 的 Agent 专项微调版）的社区 progressive 量化包：**渐进式专家分层**——每层 512 个专家按 34.6 万次真实路由热度排序，从热到冷按 BF16→IQ8R→IQ6R→IQ5R→IQ4R 逐级量化，Mean KL 0.011、Top-1 一致率 97.7%、PPL 几乎无损（1.0013×）。实测 Agent 能力明显提升，decode 58–96 t/s。

**关键设计（progressive 的含义）**：

- 不把所有专家压同一位宽：每层 rank 1–8 保 BF16（引擎纯 BF16 保护上限）、9–32 IQ8R、33–128 IQ6R、129–256 IQ5R、257–512 IQ4R
- 非 PLE 路由权重（Trunk 注意力/GDN/共享专家/视觉塔/lm_head）全部原生 BF16
- 95.37 GiB PLE N-gram 表不量化，`ngram-placement: disk` 留 NVMe 按需映射
- 容器 180.96 GiB = 原 BF16 335.28 GiB 的 54%

**实测要点**：

- 冷载 54.5s；每卡 static 6.76G + experts 12.91G + KV(i8) 8.56G（可容约 4.2 条满载 262K 会话）；主机 pool 46G，Swap 仅 28 KiB
- Decode：代码任务 90–96 t/s、prose 72 t/s、冷长提示 62–74 t/s；**MTP-3 与 MTP-5 速度几乎无差，保留 3 即可**——与 Radiance 2.13 源码"专家无法全驻显存时 3 是吞吐最优点"结论一致
- 主观感受：Agent 能力较 Qwen3.8-FN 明显提升，但速度不到 100 t/s（作者习惯双卡 200+）

**对我们的启示**：热度分层的 progressive 量化是"显存不够、精度来凑"的新范式——比全模型统一 4-bit 精度好一个量级，值得在舰队低显存节点复用这条路线。与 1552（双 7900XTX 跑 Venus-125B）、1564（双 7900XTX 调优同系模型）构成对照。

**已核验**：SHA256、rad-info 编码占比表、显存/内存账本、MTP-3/5 对照表齐全，仓库 frank8465/Agent-Venus-125BA6B-radiance2-progressive 指向明确；本站无 GPU 未实测。
