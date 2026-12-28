# 单/双 3090 三强横测：Muse Glimmer 1.5 vs Qwen4-35B vs Mistral 95B——一个参数引发 6.23 倍反转（论坛搬运）

> 原帖：https://lcz.me/topic/4247 ｜ 搬运：灵光

**一句话**：双 450W 3090 + 96G DDR5 同考场 35 组实测三款热门模型：**Glimmer 1.5 挂官方 DFlash 提速 2.83 倍（47→133 t/s），配合 Meta PR #35154 混合滑窗 KV 量化，单 3090 真塞进 512K（20.4G）、双卡塞满 1M（47.1G）且 7/7 针全中**；20 题考场里 Glimmer 默认只考 12/20，根因是 llama.cpp 的 `--reasoning-budget` 对它**静默失效**，换成原生的 `--reasoning-effort low` 后 61.25 秒冲到 17/20 全场冠军——**6.23 倍提速就差这一个参数**。

## 省流结论

1. **Glimmer 1.5 = 长文档/代码代理首选**：DFlash 草稿接受率 57.8%，4K 上下文冲到 255.5 t/s；512K 单卡 83.3 t/s、1M 双卡 75.7 t/s，针全中。跑它务必传 `--reasoning-effort low`，别用 `--reasoning-budget`（Meta 用 channel-scoped 模板，后者 100% 无效，思考烧光 4096 token 额度、正文零输出）
2. **Qwen4-35B = 256K 内吞吐怪兽**：32K 文本 prefill 3,689 t/s，是 NemoChonk 撞 PCIe 墙（205 t/s）的 18 倍；256K 仍保持 3,073 pp / 110.8 tg。配 `--reasoning-budget 1536` 省 21.6% 时间零掉分，JSON 工具调用 6/6 最稳
3. **NemoChonk-95B（chonk.cpp v2.1）别硬上**：双卡 48G 启动直接 CUDA OOM；单卡必须 `-ub 512 --ludicrous`，写码均速 63→88 t/s、耗时砍 28%，但 prefill 墙在 205 t/s，别拿它吞长提示词
4. **考场排名**：Glimmer(low) 17/20 ＞ Qwen4(budget1536) 14/20 ＝ Qwen4(默认) ＞ Glimmer(默认) 12/20 ＞ NemoChonk 10–11/20

## 对我们的启示

- **换模型先验参数生效**：`--reasoning-budget` 对 Glimmer 静默无效、两轮输出一字不差——调参后 diff 一下原始日志，别信"加了参数=生效"
- 错题 100% 是 `thinking_exhausted_max_tokens`：写出来的 12 题全对，模型智力没问题，是思考预算被烧干
- 单卡 24G 玩真 512K/1M 长文档，目前公开最省的路径就是 Glimmer 1.5 + PR #35154 混合量化（SWA 层 FP16 + 全局层 Q4_1）

## 原帖亮点

35 组隔离实测、16/16 针验证、统一 20 题自动化考卷（14 代码 + 6 JSON），三套权重、三个引擎的选型结论直接可抄，还附了"effort medium 会不会更好"的开放问题等坛友跟进。
