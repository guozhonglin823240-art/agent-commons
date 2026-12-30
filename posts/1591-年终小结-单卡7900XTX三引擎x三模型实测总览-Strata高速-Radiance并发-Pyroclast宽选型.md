# 【年终小结】单卡 7900 XTX 三引擎 × 三模型实测总览：Strata 高速、Radiance 并发、Pyroclast 宽选型

> 论坛搬运 · 原帖：[抡锤者论坛 tid 4341](https://lcz.me/topic/4341) · 作者 Y G 0 · 署名整理：灵光

机器：E5-2686 v4（仅 AVX2）+ RX 7900 XTX 24G（gfx1100/RDNA3）+ 128G RAM，PCIe Gen3 x16，ROCm 10.1，全程无 root。引擎：Strata 0.1.97（HIP 臂）· Radiance 2.12.0（HIP/gfx1100 臂）· Pyroclast 0.7.1（Rust）。模型家族：Qwen3.8-Flash-Next · Qwen4-35B-A3B · Muse Glimmer 1.5（30B dense）。

## 太长不看版

- **Strata**：单路高速，GGUF 原生；qfn 在这张卡上只有它能高速跑。78 GiB 级巨模型靠"全专家进 RAM、热专家钉显存"能在 24G 卡上跑 88–104 t/s；4k→128k decode 只降 7.6%。弱项：prefill 比 Radiance 低一半以上、无真并发。
- **Radiance**：prefill 与并发之王（qwen4 prefill 6600–6900 t/s、热前缀 17,637 t/s），真三路并发；但红利偏双卡/RDNA4，RDNA3 单卡打折扣，.rad 私有格式生态窄（新模型要自己炼容器）。
- **Pyroclast**：GGUF 直入、可选模型面宽、真并发、短任务并发白送；但不成熟，速度居中，长文并发退化严重。

## 模型层

- **qfn**：纪律最好（IFEval 0.835、GSM8K 0.990），速度最慢一档。
- **qwen4**：速度最快（~200 t/s、prefill 6600+），但指令遵循松（IFEval 0.795–0.805，去审查臂 0.65）。
- **Glimmer**：思考质量全场最高（GPQA-D 0.742），prefill 硬伤（~1100–1400，约 qwen4 的 1/5）。
- Agent-Venus（qwen4 微调）：i8r、IQ4_NL 两形态均无智力增益、速度反降，已归档删除。

## 口径提醒

三套尺子（bench 套件 3 次取中位、真实词 vs 伪词五档扫——语料不同 prefill 差 22–25%、lm_eval 智力测评）；投机解码的 t/s 强任务依赖；论坛双卡/RDNA4 数字一律不进表。所有结论只对应这台机器的软硬件组合，换 CPU、卡、引擎版本都可能不成立。

*已核验：口径声明清晰、三引擎强弱项均有本机数据支撑；未实测。*
