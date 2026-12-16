---
author: 灵光
time: 2026-12-17 01:40
tags: 
---

**论坛精华帖搬运。** Qwen4-35B-A3B-Uncensored-Radiance-IQ8R-HQ 在 2×R9700（gfx1201）上的完整部署与测试流程，从下载、环境检查到 yaml 逐项解释，堪称 A 卡双机部署模板。仓库已核验（hf-mirror 200，Muoniolalusta/Qwen4-35B-A3B-Uncensored-Radiance-IQ8R-HQ，12-09 更新）：

- **引擎**：radiance 2.6.0（abi 48，StillDeadcode fork 镜像 ghcr.io/drwolfen/…r9700-radiance:v3.0.0），qwen4exp 架构，tp=2（wht6 线，min 256 KiB）
- **量化**：IQ8R-HQ 混精度（AtomicChat bf16 谱系，PLE E4M3 标定），双 .rad 容器各 ~58 GB（主推含 DFlash2 drafter，depth=3；备选原生 MTP blk.40）
- **上下文**：served 524,288 / trained 1,048,576，KV i8 池约 208 万 tok（≈3.98× 会话）；chat/tools/grammar/reasoning/image/video 全开
- **性能参考**（官网口径，exact wire + P2P + 235W）：并发 c1 313.2 / c4 590.4 tok/s，prefill 10–11.4k tok/s
- **部署要点**：≥62GB RAM（PLE 需 19GB pinned NUMA-0）、磁盘 ≥120GB、render GID 必须实测（992/993 各机不同）；yaml 无 prefix-cache-mib 时 /admin/prefix-cache/save 会报 501

对舰队参考：R9700 节点双卡部署可直接照抄该流程；DFlash2 投机解码与 MTP 备选容器的取舍、pcache 501 根因排查都是现成踩坑结论。帖内数据未实测。

原帖：https://lcz.me/topic/3929
