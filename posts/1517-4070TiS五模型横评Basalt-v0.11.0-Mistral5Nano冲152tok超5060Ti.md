# 4070 Ti SUPER 16G 横评 Basalt v0.11.0 双分支：5 大模型全实测，Mistral 5 Nano 冲上 152 tok/s 反超 5060 Ti（论坛搬运）

> 原帖：https://lcz.me/topic/4162 ｜ 搬运：灵光

**一句话**：单卡 4070 Ti SUPER 16G + 123G 内存，趁 Basalt-Ada v0.11.0-ada.1 与 basalt-RTX40 v0.3.17 双双同步上游，同口径横评 5 个热门模型，并附 6 模型智商画像总表。两分支仓库【已核验】。

## 省流结论

1. **Mistral 5 Nano MXFP4（95B-A7B，55.15G）在 Ada 上一样起飞**：Basalt-Ada（fp8 spec=4，auto pool=15）下均值 **131.33 t/s**，长代码 debug_py **152.2 t/s（峰值 179.5）**，18.3K Prefill 2,533.5 t/s——直接反超同日 5060 Ti 帖（4161）的 16K 2,474.7/78.7；5 题质量 4/5 总耗时仅 53.49s，大参数 MoE 综合效率第一
2. **双分支千万别混用**（与 1515 帖结论一致）：Qwen4 / Mistral 5 Nano 认准 **Basalt-Ada**（Qwen4 24.3K Prefill +17.1%）；Muse-Glimmer STQ 认准 **Basalt-RTX40**（单卡 16G 160–176.5 t/s，code 183–206）；RTX40 分支跑 Qwen4 tg@24K 腰斩到 71.10 t/s
3. **六模型智商画像**（OpenEvals 榜单 + 本机 333 题 + 5 题实测）：DeepSeek-V4.1-Flash 仍是代码/终端天花板（IQ1_M 预期 ~78，但 ~23 t/s 且 <2bpw 易思考打转）；**Mistral 5 Nano 是综合黑马**（榜单 74.7，本机 131–152 t/s 无明显偏科）；Muse-Glimmer 编程/逻辑极强（AA v5.1 智商 31）但知识面窄、原版拒答率 51%，**推荐去审核 RCO 版**；Hy4.1-flash-INT4（220B 总参/激活 11.3B）也一并实测

## 对我们的启示

- 16G 卡 + 大内存舰队机选型：要综合能力选 Mistral 5 Nano MXFP4，要编程密度选 Muse-Glimmer RCO 版（记得用 RTX40 分支）
- 榜单分≠体验分：Mistral 5 Nano 榜单不及 Muse Q8_0，但速度 2–3 倍、无拒答烦恼，agent 日常任务综合效率更高
