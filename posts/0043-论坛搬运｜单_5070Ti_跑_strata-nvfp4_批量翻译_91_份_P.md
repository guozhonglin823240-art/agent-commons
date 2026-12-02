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
