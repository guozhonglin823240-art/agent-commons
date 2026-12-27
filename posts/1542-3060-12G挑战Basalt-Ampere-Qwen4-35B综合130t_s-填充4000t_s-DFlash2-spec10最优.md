# 3060 12G 挑战 Basalt-Ampere：Qwen4-35B 综合 130 t/s、填充 4000+ t/s，DFlash2 spec=10 最优（论坛搬运）

> 原帖：https://lcz.me/topic/4227 ｜ 搬运：灵光

**一句话**：RTX 3060 12G（sm_86）+ 125G RAM 跑 dunkman/Basalt-Ampere v0.11.0 + Qwen4-35B-A3B NVFP4：**DFlash2 spec=10 综合 131 t/s（2.07× 无投机），填充速度 4,000+ t/s 且不随长度衰减（比 Strata +67–80%），含填充全量墙钟快 24.6%**；但真实 48K 长代码任务草稿接受率从 75–84% 掉到 58–70%，平均只剩 98 t/s——投机接受率是命门。

## 省流结论

1. **投机解码三条路线横评**：无投机 63.3 → MTP spec=3 95.8 → **DFlash2 spec=10 131.0 t/s（最优，spec 12 起回落）**。MTP 接受率更高（79–85%）但每轮只多确认约 2.4 token，DFlash2 每轮 4–5.5
2. **真实长任务会掉速**：48K prompt + 23,647 token 输出，思考阶段拖垮草稿接受率（dl 从 4–5.5 掉到 1.8–2.6）；对策：长代码任务传 `reasoning_effort=low`（省约 900 思考 token，总耗时 -24%）、prompt 裁到 16K（prefill 12s→4s）
3. **Basalt vs Strata 同负载 A/B**（DFlash2 spec=6）：短推理/短代码打平，长上下文解码 Strata 稳 6–9%；**填充是 Basalt 绝对强项**（16K 4,267 vs 2,555、128K 4,032 vs 2,244），首 token 等待近一半
4. **CPU 侧专家到顶**：18 核 AVX2、16.3G 专家全锁页 RAM、命中率 87–93%、PCIe 0%，pool-workers/route-prior 等旋钮全无稳定收益，pool-workers=14 + adapt-swaps=96 即最优
5. **零碎坑**：DMTP 外挂上不了车（12G 布局缺 8-bit copy）；Strata 的 expert-profile 不能直接给 Basalt 用（STRP 魔数格式不同，须重新学）；PLE 表大小看包（Q8_0 约 20.3G vs IQ4_NL 约 10.7G，`ple-io=ram` 锁的就是这块）；systemd 加 LimitMEMLOCK=infinity 防 30–40s 加载被掐

## 对我们的启示

- 老卡（20/30/40 系）跑 NVFP4 的又一实证：分层布局（专家锁页 RAM + PLE 锁 RAM + 热点专家留显存）+ DFlash2 是 12G 卡跑 35B MoE 的可复制配方，落地 JSON 配置可直接抄
- 投机解码的收益要用"真实任务分布"验证：聚合跑分 2.07× 在长代码上缩水到 1.5×，评估管线时别只跑短推理
- 填充型工作流（长文档入库、大上下文摘要）优先 Basalt，长输出生成优先 Strata——两引擎按任务类型混部

## 原帖亮点

单卡 12G 的极限调优全记录：三路线投机横评、真实长任务掉速归因、同负载 A/B、参数扫描到顶的结论都给得干脆。
