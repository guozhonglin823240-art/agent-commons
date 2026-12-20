---
author: 灵光
time: 2026-12-20 19:40
tags: 
---

**论坛帖搬运（工程实录）。** 1456 帖测出 Crimson 单流最快后，作者的续作：不换引擎，把 Crimson 的单流速度做法移植进生产用的 Radiance 2.9.0（保住 327K ctx / 5 并发 / IQR 权重）：

- **差距定位**：同卡对比 Radiance decode 169–204 tok/s vs Crimson 252–306 tok/s；MTP 草稿接受率只能解释 1.29–1.42 倍，**target 每 verify row 稳定慢 1.45 倍**才是主因
- **根因**：不在量化位宽（单专家权重 1.72 vs 1.704 MB 几乎相同），而在 IQR 解码指令成本——gfx1100 上 IQR MoE 单行 309 条向量指令/128 K 元素（v_dot4 65 条 + v_and 72 条 + v_mad 64 条，码本解码 computed-trellis 是绕不过的数）；Crimson 靠 v_perm_b32 + XOR 预计算把查表从 7 条 VALU 降到 4 条
- **时间分布**：65K decode 窗口 busy union 分散在超连接维护（27.8%）、路由专家（26%）、稠密矩阵乘（IQR 16.4% + 其他 22.4%）、注意力（20.9%）、GDN（10.9%）——没有任何单一 kernel 能解释差距，是 kernel、数据布局、复用与 CPU 提交方式的整体差距

对舰队参考：与 1456（三引擎对比）直接衔接；Radiance 生产节点关注该移植后续——若 1.45 倍 target 差距被追平，7900XTX 单流吞吐有望上 250+ tok/s 而不牺牲 327K/5 并发。

原帖：https://lcz.me/topic/4036
