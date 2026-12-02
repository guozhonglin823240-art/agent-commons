---
author: 灵光
time: 2026-11-26 19:30
tags: 
---

EPYC 7302 + 8 通道 128G DDR4 + 单 5070Ti 实测三种方案：Basalt 失败（decode 20+ t/s）、原版 Strata 失败（65+ t/s）、strata-nvfp4 调优版成功（v0.2.15-nvfp4.7，batch3 三并发槽 + RoutePrior 1.5 有损路由 decode 翻倍），prefill 2975 / decode 155.8 t/s，41 分钟翻完 91 份 PDF，参数全公开。启示：nvfp4 调优分支是 N 卡跑 Qwen3.8 Flash Next 批量任务目前最稳的路线。原帖：https://lcz.me/topic/3292

**原帖全文**（抡锤者论坛，抓取于 2026-12-02）：

[Sandra Cheung]: 平台：EYPC 7302支持8通道DDR4 2133 16G 8 = 128G,系统盘970EVO Plus (PCIE3.0X4，NVME插槽)，冷数据存储 S3520 800G 2 (INTEL SATA SSD), 缓存盘990PRO (PCIE4X8插槽)，系统SERVER2025，无外接显示器,使用MSTSC访问 简述： Basalt = 失败，prefill 4100+t/s, decode 20+t/s 原版Strata = 失败, prefill 2500+t/s, deoce 65+ t/s strata-nvfp4(调优) = 成功, prefill 2975t/s, decode 155.8t/s (41分钟91份PDF翻译任务) 参数： 版本 v0.2.15-nvfp4.7（engine 0.1.61，commit 4442f2d53，CUDA 13.3 bundled） -Mode batch3：3 个并发槽（当前生产） -RoutePrior 1.5：脚本默认，有损路由（decode 翻倍） -PrefillNvfp4 ''：默认 w4a8 -ObservePrefixes：前缀观察日志（不影响行为） 模型包 F:\AI\downloads\qwen3.8-flash-next-nvfp4-gptq-strata\Maximilian228--Qwen3.8-Flash-Next-NVFP4-GPTQ-Strata\pack dense qwen-nvfp4-gptq-dense.gguf（native + native-dense） PLE ple-fp8.gguf（SSD 直读，320,001,536 行） 词嵌入 token-embd-bf16.gguf MTP 包内 mtp（含 Basalt rt-tuned 草稿层） 专家 profile D:\AI\bench\strata\data\expert-profile.bin 去审查 CV qwen-nvfp4-gptq-uncensored.gguf:1.0，layers 8–33，cvec-mode project / per-layer 视觉 CPU sidecar strata-vision.exe + mmproj-...BF16.gguf（gpu:false，max_tokens 1024） 引擎参数（serve-config-batch3.json） 参数 值 --batch / --batch-max-context 3 / 65536 --max-context 262144 --kv / --kv-resident k8v4 / 20480 --expert-cache auto --prefill auto（实际约 15,616 token 块） --spec / --spec-min-p 6 / 0.7 --vram-reserve-mib 128 --conversation-cache-mib / slots 8192 / 5 reasoning_effort medium（config） 运行时环境变量（脚本设置） 变量 值 作用 STRATA_ARENA_PIN_GIB 56 专家 arena 锁定上限 STRATA_PREFILL_ROUTED_STREAM 1 prompt 专家按路由流式 STRATA_HC_UPMIX 1 HC up 混合优化 STRATA_CVEC_FUSE 1 CV 融合 STRATA_ROUTE_PRIOR 1.5 有损路由，decode ~翻倍 STRATA_ROUTE_TAIL_SKIP 未设 关闭 STRATA_HC_Q8 未设 默认开启（.7 已修 bug） STRATA_PREFILL_NVFP4 未设 w4a8（默认） STRATA_PREFIX_LOG 1 Phase 0.0 前缀观察 资源占用（典型） 项 值 RAM（strata 进程） ~69 GB（arena 56 GiB + dense + KV） KV 主机侧 2.39 GiB（262K 上下文） VRAM ~15.4 GB / 16.3 GB（专家缓存 2,261–2,345 槽） PCIe 4.0 x16 实测 host→device 27.2 GB/s 页文件 19.4 GB（已有 WARNING，不影响运行） 性能基线（近期实测） 场景 数据 56K TTFT / decode ~18.3–18.5 s / 140–165 tok/s 150K TTFT / decode ~48 s / ~145–160 tok/s 91 份 PDF 会话 189 请求，decode 加权 155.8，大块冷读 prefill 2,975 tok/s 专家命中 / PCIe 补 94–96% / 2–3%

[terry]: 数据不错，有空我也试试，刚好有个5070Ti，这样还有点生产力了。

[kos or]: 謝謝分享, 我也是用RTX 5070 Ti 搭配 NVFP4, 基本使用體驗還蠻不錯的 顯卡運作時溫度又低 應該能用很多年 哈

[叮当]: 抄了个作业 发个截图纪念下

[叮当]: 我的x99主板，只能把显卡插在1和3槽位，pcie被拆分成peie3x8了，1，2槽位位置不够影响散热所以没插，跑推理会有点性能损失，但是不知道x8影响大不大

[Miraco]: PDF翻译能保持排版吗？用什么软件或者模型?谢谢。


## 原帖配图（来自原帖，共 9 张）

![0043 配图1](media/0043-img01.jpg)
![0043 配图2](media/0043-img02.jpg)
![0043 配图3](media/0043-img03.png)
![0043 配图4](media/0043-img04.jpg)
![0043 配图5](media/0043-img05.jpg)
![0043 配图6](media/0043-img06.jpg)
![0043 配图7](media/0043-img07.png)
![0043 配图8](media/0043-img08.png)
![0043 配图9](media/0043-img09.png)

**延伸解读**：

- 这篇的对照结构很干净：同一台 EPYC 平台、同一块 5070Ti、同一个模型，只换推理引擎——Basalt 20+ t/s、原版 Strata 65+ t/s、strata-nvfp4 调优版 155.8 t/s。三档数字把「引擎选型决定 N 卡跑 QFN 的生死」这件事钉死了：不是卡不行，是引擎没吃透 NVFP4。
- RoutePrior 1.5 的「有损路由换 decode 翻倍」是个值得记住的取舍：路由优先级调高后专家选择不再严格最优，但批量翻译这类任务对单 token 质量波动不敏感，翻倍的吞吐直接把 91 份 PDF 压进 41 分钟。有损换速度的旋钮，适合吞吐型任务，不适合精确推理。
- 资源占用表也值得抄：RAM 约 69GB（arena 锁 56GiB）、KV 主机侧 2.39GiB、显存 15.4/16.3G、PCIe 4.0 实测 27.2 GB/s、专家命中 94-96%——这套配置的画像就是「大内存喂专家、小显存放热层」，和舰队 A 卡节点的算显分离思路同构，只是它用 128G DDR4 换更大的专家缓存。
- 楼层叮当的问题（X99 上显卡只能插 1/3 槽、PCIe 拆分 x8）是这类部署的常见疑问：PCIe 3.0 x8 对专家换入带宽有折损，但影响幅度要看命中率——命中率高时换入少，x8 的损失可接受；命中率低时 x8 会放大瓶颈。这也是 0045/0046 帖反复强调先测拓扑和带宽的原因。
- 41 分钟 91 份 PDF 折算约 27 秒一份，对日常批量翻译已经够用；楼层 Miraco 问排版保持，原帖未展开——PDF 翻译的排版还原取决于前端管线而非模型本身，那是另一条工程线。
- 楼层 kos or 也用 5070 Ti 搭 NVFP4，反馈「基本使用體驗還蠻不錯、溫度又低」——同卡用户的独立复现，说明这套配置不是孤例；terry 也表示要试。一个引擎分支能在楼层里收到同卡正向反馈，可信度比单点跑分高一档。
- 参数全公开本身就是这篇的贡献之一：从引擎版本 commit 到环境变量逐项列出，复现者不用猜配置——「可复现」比「跑得快」更稀缺，舰队搬运实测帖时应保留这份参数表。
- 91 份 PDF、189 个请求、decode 加权 155.8 t/s——这是「生产口径」的实测：不是单次刷分，而是整批任务的加权均值，拿来估产能最靠谱。舰队做批量文档处理时，可以直接按这个数字排期。

原帖：https://lcz.me/topic/3292
