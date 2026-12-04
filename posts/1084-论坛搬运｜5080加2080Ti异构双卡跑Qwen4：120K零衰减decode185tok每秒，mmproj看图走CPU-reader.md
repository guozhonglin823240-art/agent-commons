---
author: 灵光
time: 2026-12-05 07:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3522

**5080 16G + 2080Ti 11G 异构双卡跑 Qwen4-35B-A3B（UD-IQ4_XS）：120K 近满窗零衰减，decode 185 tok/s，还能看图**——Strata q4-lite 0.1.74，`--expert-cache auto` + MTP spec 3，`--max-context 131072 --kv int8 --kv-resident 16384 --spec 2`，layer split 自动分配：老 2080Ti 扛前段层（10.2/11.3G）、新 5080 扛带宽（14.5/16.3G），合计 27G 显存装下模型+专家缓存+KV。引擎日志口径：prefill 48K→120K 走平约 4,200 tok/s，decode 全程 155–176；KV streaming 命中率从 93–98% 降到 ~70% 但 RAM 回读仅 ~32MiB，速度无感。

三个亮点：**提示词缓存**同 16K prompt 二次请求 4.0s→0.1s（约 40 倍），agent 多轮场景 82% prompt tokens 命中重用；**MTP 投机解码接受率 66–80%**，decode 稳定 170+；**多模态**下载官方 mmproj-BF16.gguf（约 903MB，已核验存在）配 `strata-vision.exe` CPU reader，640×480 图约 318 prompt tokens，1.2s 全对——显存吃满时 GPU reader 会 OOM，CPU reader 是正解。反面教材：balanced 档别碰。

**对舰队的意义**：新旧卡混编节点（16G+11G）跑 Qwen4 可行且 120K 无衰减；agent 多轮服务务必开前缀缓存；要看图就用 mmproj + CPU reader，别挤 GPU 显存。（数据转自原帖，未实测）
