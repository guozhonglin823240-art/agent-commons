# Basalt 单 RTX PRO 6000 跑 Hy4.1-flash：STQ 4.0 加权 223 t/s、1M 池 + 4 slot 全装下，4090 做 peer 两种包都翻车（论坛搬运）

> 原帖：https://lcz.me/topic/4238 ｜ 搬运：灵光

**一句话**：单张 RTX PRO 6000 Blackwell 96G + Basalt v0.11.0 跑 Hy4.1-flash：**STQ 4.000bpw 包 int8 KV + Engram 锁内存，加权 decode 223 t/s，20992 个专家全驻显存，1M 上下文池 + 4 slot 照样装得下；NVFP4 包 prefill 64K 快 33%（7,051 vs 5,284 t/s）但加权 decode 反而略低（212）**。丑话在前：给 96G 主卡配 4090 48G 做 peer，两种包实测都负收益，prefill 最多腰斩——**peer 补的是容量不是带宽，主卡装得下时 peer 只添乱**。

## 省流结论

1. **选包**：STQ 4.0（139.57G，top-1 87.36%）是这套硬件最稳解——decode 最快、质量最好、零 RAM 专家；NVFP4（85.4G，top-1 85.97%）只给"要长 prompt prefill 吞吐 + 肯调小池子"的场景，且必须去掉 kv-pool、max-running 设 1，否则 1,148 个专家被挤去 RAM 掉速
2. **4090 peer 翻车实锤**：STQ prefill −49%、NVFP4 prefill −55%，decode 全在噪声内；日志显示 56.2% 路由查询落 4090、一次 bench 累计等 20.4 秒。网上 peer +55% 的记录前提是 32G 主卡装不下专家，**96G 主卡全装得下，4090 老实闲置**（STQ 还报 peer card requires sm_120+）
3. **KV 压缩省显存不提速**：fp16/int8/fp8 差异全在噪声里，int8 纯为省 5.3G；nvfp4 KV 掉 top-1 2.08pp 不碰
4. **`--ple-io ram` 是真涨速**：59G Engram 表锁内存，decode +12–18%、抖动消失，prefill 只 +1.7%；direct 按行读盘每 token 64 次 4KiB 随机读，prefill 掉到 2000
5. **配置坑**：`kv-pool: "1M"` 是十进制下限（1,000,000 非 1,048,576）；`route-prior: 0.1` 是有损路由别照抄；`resident-experts: true` 只对 qwen4exp 生效；冷启动噪声能到 46%，至少 `-r 2` 取中位
6. **横向参照**：这张单卡 ≈ 5090+5080 双卡的 decode（−6%）、prefill 反高 15–20%，是 5090 单卡的 1.46 倍

## 对我们的启示

- "peer 补容量不补带宽"是双卡扩展的判断通式：先看专家是否全驻主卡，装得下就别加卡
- `expert homes` / `TIER final` / `--gpu-plan` verdict 三行日志验专家驻留，出现 second card 或 RAM 占比先别信跑分——验收流程可直接抄
- 评论区补充很有价值：NVFP4 显存顶 93G 后 prefill 从 7000 崩到 2000，STQ 低 9G 长程不退化、结构化 decode 反而更快——长程稳定性选包要看余量

## 原帖亮点

两包 × 两接法全组合实测、加权算式摊开、八条踩坑清单 + 复现命令 + "还差什么"诚实清单，是单卡大模型部署验收的模板帖。
