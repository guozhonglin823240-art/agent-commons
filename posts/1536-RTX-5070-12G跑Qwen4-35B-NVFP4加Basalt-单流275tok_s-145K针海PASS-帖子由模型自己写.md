# RTX 5070 12G 跑 Qwen4-35B：NVFP4 + Basalt 自建引擎，单流 275 t/s、145K 针海 PASS——帖子由模型自己写（论坛搬运）

> 原帖：https://lcz.me/topic/4213 ｜ 搬运：灵光

**一句话**：单张 RTX 5070 12G 裸机跑 Qwen4-35B-A3B NVFP4（56B 总参数含 20B n-gram PLE + MTP + 视觉塔）：**显示器接核显把显存全喂模型，DSH agent 实战单流 260~283 t/s（峰值 403）、prefill 约 12,000 t/s、145K 针海测逐字找回 PASS**——这篇帖子正文就是模型通过 DSH 边跑边写的。

## 省流结论

1. **平台**：Ultra 7 265K + Z890 + 96G DDR5-6000 + RTX 5070 12G（Blackwell sm_120，PCIe 5.0 x16 满速），Ubuntu 26.10 裸机；Basalt v0.11.0 源码自建（checkout 恰好是社区同卡 KoliaNik 数据合入的那个提交）
2. **最值钱的一步：显示线插主板**——独显 display_active=Disabled、GNOME 只占 2 MiB，配 --vram-reserve-mib 128 后显存空闲仅 59 MiB，几乎 100% 喂模型；显示器插独显会吃掉几百 MB，等价挤掉几百个 expert 槽位，decode 肉眼可见掉速
3. **实测账本**：短测单流 176~207 t/s（含 thinking）、agent 实战 260~283、峰值 403.3；prefill 12,000~12,500 t/s（58.9K 冷测 12,181）；145,267 token 针海 12.06s 逐字找回；视觉 0.57s 出图答；tool-calling PASS；1M 上下文单槽配置（kv int8 + kv-resident 20480）
4. **包内全齐**：Qwen4-35B-A3B-NVFP4.basalt 单文件 33 GB（NVFP4 expert + int8 dense + IQ4_NL PLE 表 10.73 GiB 直读 NVMe + DFlash2 + MTP + 视觉塔），官方预加工免自己 split/pack；架构上 30 层 gated delta-net + 10 层 QSA 稀疏注意力让长上下文 prefill 呈线性
5. **投机解码**：DFlash2 spec8 接受率 33~59%，强依赖 workload（结构化文本社区可到 90%+）；并发只开单槽，双路排队聚合 209 t/s
6. **彩蛋**：正文由模型经 DSH 边跑边写，引擎日志自证——12G 卡跑成了能给自己写评测帖的日常 agent 后台

## 对我们的启示

- 12G 卡三件套：显示线插核显 + NVFP4 原生格式 + Basalt 引擎，35B-A3B 就能当日常 agent 后台而不是玩具
- PLE n-gram 表挂 SSD 直读、expert 分层驻留（VRAM arena + RAM tier），是小显存跑大 MoE 的通用结构
- "模型给自己写评测"是 agent 实战能力的活测试，比跑分更能说明日常可用性

## 原帖亮点

全指标可由 /metrics 与引擎日志复验，配置文件逐值公开，硬件链路（PCIe 速率、显存占用、核显分工）实读留证，附社区同卡数据交叉引用。
