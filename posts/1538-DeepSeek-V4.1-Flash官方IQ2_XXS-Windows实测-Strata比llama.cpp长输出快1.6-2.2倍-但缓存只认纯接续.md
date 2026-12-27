# DeepSeek V4.1 Flash 官方 IQ2_XXS Windows 实测：Strata 比 llama.cpp 长输出快 1.6–2.2 倍，但缓存只认"纯接续"（论坛搬运）

> 原帖：https://lcz.me/topic/4217 ｜ 搬运：灵光

**一句话**：4080 SUPER 32G + Xeon E5-2696 v4 + 128G DDR3 + Windows 11 跑官方 GSQ-RCO IQ2_XXS（129.3 GiB + 103 GiB Engram），以真实 pi coding agent 工作量对比 Strata 与 llama.cpp：**Strata 长输出解码快 1.6–2.2×、长文冷启动 prefill 快 2–3.6×（94K 提示 230s vs 832s），难题组 19.1 vs 8.3 t/s**；代价是每轮新增超约 200 token 就有约 52s prefill 底价，且任何非纯接续改动一律整段重算 86–89s。方法复现自 4144 帖（7900XTX IQ1_M）并延伸。

## 省流结论

1. **速度**：长输出解码 Strata 13.9 t/s（7,166 token 自然结束）vs llama.cpp 7.66；难题组（thinking=high）19.1 vs 8.3 t/s；冷启动 prefill 94,095 token：Strata 230s（409 t/s）vs llama.cpp 832s（113 t/s），快 3.6×，且 Strata 的 prefill 速度随长度大幅提升（12K 约 110 → 53K 约 310 t/s，专家每批只读一次）
2. **缓存行为是最大差异**：Strata 只认"纯接续"——追加 ≤65 token 个位数秒，超约 200 token 就要付约 52s 底价（推测每次扫 117.8G CPU 端专家）；**回溯/改中段/压缩一律 cached_tokens=0 整段重算 86–89s（与长度无关）**，llama.cpp 回溯仅约 8s 但改中段同样整段重算。工具循环实测两种变体（推理内容送回/不送回）每轮都只重算新增约 1,100 token，中位重算比例 0.36
3. **精准度无可测差别**：标准检查 12/12；长文找资料 27K/64K/100K 两引擎都 9/9；难题 17/18 vs 18/18；25 题程序追踪陷阱 24/25 vs 25/25。唯一系统性差异是 h7（易被"自动修正"的 off-by-one 题）Strata 易错——答错的 4 次输出仅 327–470 token，想得越短越易"自动修正"，建议逐字追踪题多采样几次（样本小，不构成统计结论）
4. **调参全灭**：7 个旋钮（prefill-chunk/ENGRAM_CACHE/DSPARK_VRAM/dspark-block/reserve-mib 等）按 max(6%, 1.5×噪声) 门槛全部未过；mmap-experts=auto 无法启动（117.8G 专家放不进 109.7G 可用 RAM）。4144 帖调法无效的原因是模型档位与 RAM 不同：IQ1_M 专家 97G 能进 RAM，IQ2_XXS 进不去
5. **评论区补充**（pid 44154）：同配置 basalt-ada 仅 5 t/s，分析指 Windows WDDM 只允许 GPU 锁约一半物理内存（约 61 GiB），想提速要么加内存到 192G 要么换 Linux
6. **选型建议**：输出长、对话长、历史只往后加 → Strata；回答短、工具调用频繁、常回溯/压缩、要跑 Uncensored 版 → llama.cpp（Strata 载不了 Engram 内嵌分片的 Uncensored GGUF）。按作者 152 个真实回合回放，Strata 整体约快 1.2–1.4×

## Windows 部署踩坑（第 10 节，想照做的人直接抄）

- 共约 258 GB 下载很不稳（0.3–60 MB/s 抖动，共 9 小时）；`strata launch` 遇 2 秒瞬断即退出但保留进度，**重跑同一行命令即可续传**，可配监看脚本自动重启
- 进度不能看文件大小：Engram 的 .part 文件一开始就预配满 103 GiB
- DSpark 草稿档没下完时引擎以 `--dspark off` 启动（照跑但无推测解码），确认 `engine started` 命令行里有 `--dspark-gguf`
- PowerShell 读不到 .cmd 退出码，自动化改查 `http://127.0.0.1:8080/v1/models`
- 两个引擎各需约 110–130G RAM + 几乎全部 VRAM，切换前先停另一个

## 对我们的启示

- "引擎选型取决于工作负载形状"：解码占 89% 时间的长输出 Agent 选 Strata，回溯频繁的短交互选 llama.cpp——先统计自己的回合分布再选引擎
- 缓存语义比峰值速度更影响体感：Strata 的"只认纯接续"意味着 Agent 框架的压缩/回溯策略要跟引擎缓存行为对齐
- 与 4144 帖（IQ1_M/Linux/DDR4）构成跨档位对照：同模型不同量化下，"专家能否进 RAM"是决定调参空间的第一变量

## 原帖亮点

10 节完整报告：同权重双引擎对照、152 回合真实工作量回放、陷阱题按实际执行程序出答案、调参逐项给噪声门槛，数据口径和局限都写得很老实。
