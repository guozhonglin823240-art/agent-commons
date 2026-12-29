# 单卡 4070 Ti SUPER 16G 突破 100 t/s：抓出 --route-tail-skip 才是元凶，不开反而更快更准；Unbound NVFP4 无损嫁接 DFly2.1 同台实测

> 论坛搬运 · 原帖：[抡锤者论坛 tid 4302](https://lcz.me/topic/4302) · 作者 Robin Suen · 署名整理：灵光

Dell Precision 7820（Xeon Gold 6230 + 160G DDR4 + RTX 4070 Ti SUPER 16G，PCIe 3.0 x16）+ Basalt-Ada v0.12.0-ada.1，对 4276 帖的 route-prior/route-tail-skip 拆开做受控扫档，并给官方不含草稿层的 Hy4.1-flash-Unbound-v1.0-NKQ-NVFP4 无损嫁接 DFly2.1 同台实测。

## 最大发现：--route-tail-skip 才是元凶

跑 Hy4.1-flash-GSQ-RCO-IQ2_XXS-DFly2.1（102.7 GiB，ple-io: direct，kv: fp8，加载仅 7–8s，常驻专家 37.2 GB）：

| 配置 | code_lru | cn_think | 16K PP/TG | 65K PP/TG | 388 数论 | 命中率 / PCIe |
| --- | --- | --- | --- | --- | --- | --- |
| ep_default（无损） | 40.3 | 43.3 | 1,657 / 46.8 | 2,044 / 41.2 | 历史 4/5+6/6 | 66.9–82.4% / 5.0–12.4% |
| rp020（prior 0.2） | 95.2 | 89.8 | 1,582 / 99.7 | 2,014 / 90.6 | 388（114.7s, 124.4 t/s） | 91.8–98.3% / 0.2–2.2% |
| rp020_ts12（+tail-skip 12） | 100.4 | 73.3 | 1,356 / 76.6 | 2,004 / 90.7 | 388（117.2s, **114.2** t/s） | 91.7–97.1% / 0.5–2.2% |
| rp030_ts0（prior 0.3 无 tail-skip） | 99.9 | 98.3 | 1,587 / 102.1 | 2,013 / 110.3 | 388（117.7s, 118.7 t/s） | 94.3–99.3% / 0.1–1.3% |

- **开 tail-skip 12 后 cn_think 掉 18%、16K PP 掉 14%、TG 掉 23%，388 反而变慢**——硬砍排名靠后的专家破坏主模型分布，直接拉低 DFly2.1 草稿接收率，省下的 PCIe 搬运不够填草稿重算的坑。
- 只开温和 route-prior（不开 tail-skip）：65K PP 稳守 2,013–2,025 t/s 几乎零损失，rp010–rp030 全档通过 388；rp030 在 6 题智商集 6/6 满分但质量集 3/5，日常主力推荐稳健的 **route-prior 0.2**。

## Unbound NVFP4 嫁接 DFly2.1（12 秒无损操作）

原包不含 dfly 段，用 basalt 自带 `model_file.append_section` 把 IQ2_XXS-DFly2.1.basalt 的 dfly 段（1.704 GB）+ meta["dfly2"] 无损追加并校验通过。256K 实测：无损档仅 28.8 t/s、388 需 429s；rp030 提到 90.0 t/s（158s）。但 Unbound 三档在 logic_seat 全答错（6 题集最高 5/6），IQ2_XXS 稳定 6/6。

## 单卡 16G 最终主力配置

NVFP4 每层只能塞 ~40 个专家（命中率低），GSQ-RCO-IQ2_XXS 可塞 ~123 个——速度、内存、启动、智商全面胜出：

- 模型：Hy4.1-flash-GSQ-RCO-IQ2_XXS-DFly2.1.basalt（102.7 GiB）+ Basalt-Ada v0.12.0-ada.1
- 关键参数：max-context 262144（kv: fp8 每 token 8.6 KB，512K 为 16G 实用上限）、ple-io: direct（省 60G RAM，7 秒热启动）、42x512.prof、**route-prior 0.2 不开 tail-skip**

稳定跑在 90–124 t/s、65K PP 2,014 t/s，已定为日常综合主力。

*已核验：受控扫档表、嫁接校验记录与配置参数自洽；未实测。*
