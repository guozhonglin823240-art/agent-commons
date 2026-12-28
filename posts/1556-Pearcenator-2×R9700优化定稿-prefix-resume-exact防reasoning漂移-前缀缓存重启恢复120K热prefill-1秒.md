# Pearcenator 2×R9700 优化定稿：prefix-resume exact 防 reasoning 漂移，前缀缓存重启恢复 120K 热 prefill 1 秒（论坛搬运）

> 原帖：https://lcz.me/topic/4250 ｜ 搬运：灵光

**一句话**：2×R9700 跑 Hy4.1-flash IQR-V4 的优化终版报告（4242 的完整前后对比）：**精度优先放弃 nearest 前缀续接——它热测更快但会让 longctx 的 reasoning 文本漂移，exact 模式 20/20 逐题 SHA256 与基线完全一致**；配合 prefix-cache-save，重启后 0.5 秒加载 12 万 token 缓存，120K 热 prefill 从 65.6 秒降到 1 秒级。

## 省流结论

1. **nearest vs exact 的取舍**：nearest 热 prefill 0.287s vs exact 1.020s，但 reasoning 漂移 1 处；精度优先选 exact，20/20 hash 全同——**前缀缓存模式是精度参数，不只是速度参数**
2. **前缀缓存重启恢复是隐藏大招**：`prefix-cache-save` 落盘 + 重启加载 120,824 tokens/1.58GiB/0.5s，长前缀业务（固定 system prompt、长文档底座）收益远大于调速度
3. **prefix-cache-ttl: 0**：长前缀不因空闲过期；120K needle 计时对缓存状态极度敏感，冷热数字不能混比
4. **冷性能没提升**：120K 冷 prefill 65.8→65.6s 持平，单流短解码 58–63 t/s 在波动带内——这轮优化全部收益在热路径和稳定性，别期待冷启动提速
5. **稳定性收尾**：双卡 250W/-80mV 对称、cards-differ 消失、preempted=0、KV 284,116 tokens、MemAvailable 9.6–10.3G

## 对我们的启示

- 长期在线的 Agent 服务：把"前缀缓存落盘+重启恢复"列入部署清单，比抠冷启动速度值钱得多
- 改任何缓存/续接参数后，用逐题 SHA256 对拍验证输出不变——速度对比必须区分冷热两条线
- 4242（状态报告）+ 本帖（前后对比）合起来是 R9700 TP2 跑 Hy4.1 的完整档案；当时"泛用增量有限"的判断维持，但 exact/nearest 结论通用

## 原帖亮点

版主升精华。保留/放弃/未做三栏交代每个决定的原因，冷热数据分开报、波动带如实写，工程验收的诚实模板。
