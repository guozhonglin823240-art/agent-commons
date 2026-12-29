# Basalt v0.12.0 深度评测：5060Ti 16G + Muse Glimmer 1.5 30B Dense 正式跨越实用门槛（4K→390K、512K 带宽反转、struct 497 t/s）

> 论坛搬运 · 原帖：[抡锤者论坛 tid 4288](https://lcz.me/topic/4288) · 作者 馨歆 · 署名整理：灵光

RTX 5060 Ti 16GB（205W，PCIe 3.0 x8）+ Xeon E5-2686 v4 + 112 GiB DDR3 + Windows，从 Basalt v0.11.0 升到 v0.12.0 后，Muse Glimmer 1.5 30B（STQ 3.00bpw）脱胎换骨：从 64K 玩具一跃成为 256K/400K 实用主力，struct 冲上 497 t/s，日用反超 Swift-Qwen4。

## 三大质变

1. **上下文彻底解锁**：v0.11.0 在 Windows 桌面开 int8 + DFlash 2 + vision 只能稳 64K–109K（128K 差 241 MiB）；v0.12.0 靠 prompt buffer 减负（#5204，-232 MiB）+ 自动把 0.70 GiB token_embd 移入锁页内存，同样全显存 KV 直接冲上 fp8 256K / int8 240K / nvfp4 400K（上限 434K）。关掉 DFlash 2（spec=0）甚至能跑 fp8 565K / nvfp4 973K。
2. **速度全维度暴涨**：basalt-bench pp16K/32K/64K +44~52%（fp8 达 1,880/1,782/1,602 t/s）；STQ 32 行验证窗口（#4703）让 tg struct 冲到 454–497 t/s（+33~44%，平均草稿长度 14.94→21.98–24.57）；短上下文日用加权 Decode 232.1–236.5 t/s（+31~34%），正式反超同口径 Swift-Qwen4-35B 的 231.0——且几乎 0 GiB 专家内存占用。真实长对话：4K–16K 73–81 t/s、64K 64 t/s、253K 36–43 t/s、390K 33 t/s。
3. **nvfp4 彻底翻身**：v0.11 里 64K 暴跌 -27% 的 nvfp4，v0.12 上 64K 反飙 63.9 t/s（+58%）、128K 54.9（+67%）、390K 稳 33.3；5/5 大海捞针全命中（含 nvfp4 380K@90%），fp8 256K 与 nvfp4 400K 双双 12/12 满分；ViT 视觉 TTFT 砍半至 0.35–0.39s 且读图零掉速。

## 顺带实锤一个 512K 大坑

PCIe 3.0 x8 + DDR3 上跑 512K + spec=16 + `--kv-resident auto`，每窗跨总线拉回 2.25–2.66 GiB KV，把 Decode 锁死在 7.2–7.3 t/s；**满载 508K 时关掉 DFlash 2（spec=0，13/13 层全显存）反而快 3.57×（25.7 t/s）**——低带宽平台大上下文，投机解码深度要反向调。

## 口径提醒

232.1–236.5 t/s 的"日用"分是被占 35% 权重的短上下文 tg struct 拉高的基准分，评估真实体验请直接看长对话档位（64K 64 t/s、390K 33 t/s）。

*已核验：两代版本 bench 对照表、上下文上限实测与 512K 反转数据自洽；未实测。*
