# 老卡再战：单张 RTX 3090 跑 Muse Glimmer 1.5 30B，47 到 157 t/s，真 256K 长上下文——Agent 场景缓存复用比 Decode 峰值更重要

> 论坛搬运 · 原帖：[抡锤者论坛 tid 4328](https://lcz.me/topic/4328) · 作者 JumpEggKiller · 署名整理：灵光

i9-9900KF + RTX 3090 24G + 64G DDR4 + Windows，NInfer-all 2026-12-19.7 跑 Muse Glimmer 1.5 30B Uncensored NVFP4。作者深度对比后认为：Agent 任务上该稠密模型的质量、任务完成速度、目标一致性都比 Qwen4 35B-A3B 各版本更高。

## 路线与 DFlash2 调优

MGX 加载失败；llama.cpp Q4_K_M 只有 39–54 t/s；NInfer NVFP4 原生支持视觉、W4A8-int、DFlash2。投机参数不是越长越好：

| 配置 | 热 Decode |
| --- | --- |
| W4A8-int 无投机 | 51.8 t/s |
| + DFlash2×4 | 129.2 |
| **+ DFlash2×6 + Lookup8（★）** | **157.2** |
| + DFlash2×8 + Lookup8 | 113.4（反掉） |

最佳 Draft 6 / Min-P 0.7 / Lookup 8，较无投机基线约 3.2 倍冷解码加速。

## SK4V4 长上下文：越长越值

| 上下文 | INT8 热 Decode | SK4V4 | 提升 |
| --- | --- | --- | --- |
| 8K | 155.8 | 163.5 | +5% |
| 64K | 109.1 | 150.6 | +37.9% |
| 128K | 86.5 | 141.8 | +63.8% |
| 256K（249,350 tok 实输） | — | 136.0 | — |

256K 档最低剩余显存约 4.4G；热态指长前缀复用。

## Agent 并发与生产候选

- 8K×8 整卡吞吐 168.8 t/s 最高，但每路 28.7 t/s 体验差，交互式 Agent 别默认开八路。
- **双槽常驻只用一路几乎无损失**（85.6 vs 85.7 t/s），128K 双槽切换回访缓存命中 99.911%。
- 推荐生产候选：日常 128K×2 槽 / 轻量 32K×2 / 超长文档 256K×1；NVFP4 W4A8-int + SK4V4 KV + DFlash2 Draft6。

## 结论

3090 老卡依然能跑 30B 高速推理 + 真 256K 单路长上下文；Agent 场景里缓存复用、首正文响应、长上下文与并发调度比 Decode 峰值更重要。

*已核验：DFlash2 梯度、SK4V4 对照与并发表自洽；未实测。*
