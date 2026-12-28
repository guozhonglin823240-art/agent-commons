# 9060XT 16G + Radiance 跑 Qwen4-35B：冷 prefill 6100+、4 路并发 414 t/s，附六条避坑（论坛搬运）

> 原帖：https://lcz.me/topic/4246 ｜ 搬运：灵光

**一句话**：论坛首帖补上 RX 9060 XT 16G：Ubuntu + Docker Radiance 2.13.0 跑 Qwen4-35B-A3B IQ4R-V4，**冷 prefill 峰值 6,100+ t/s（16K–64K 甜点区）、单路 decode ~150 t/s、4 路并发聚合 414 t/s（单路仍 104）、240K 针 43.4 秒 100% 召回**——16G 卡 + 64G 内存的入门 RDNA4 完全可日用，瓶颈是 32CU 算力不是带宽。

## 省流结论

1. **Docker 三道门槛**：`ulimits.memlock: -1`（专家分层要 mlock 大量主机内存）；自定义 seccomp 放行 io_uring + NUMA（mbind/set_mempolicy，否则 n-gram 表加载不了）；healthcheck `start_period` 给足 15m（SATA 盘加载 80s，别被杀进重启循环）
2. **内存门槛 ~48G**：主机池 20G + n-gram 表 19G + 快照 2G + 系统 7G；32G 内存装不下，需调小 host-pool 或换小量化
3. **测速必须加随机 nonce**：重复 prompt 命中前缀缓存，测出过 26,235 t/s 的假 prefill
4. **THP=always 是负优化**：prefill 反跌 18–20%，与"大页更快"的通用建议相反，保持 madvise
5. **i6r 不是万能甜点**：KV 容量 +29%（70.5万→91.1万 token）但 prefill 慢 ~10%；单用户 i8，多用户长上下文再上 i6r
6. **算力瓶颈实锤**：把过 PCIe 的专家从 15.5G 砍到 12.4G，prefill 纹丝不动——分层参数别折腾了；QSA score plane 显存 = batch × (max-model-len/4) × 4 字节，256K 下 batched tokens 卡死 8192

## 对我们的启示

- 16G 入门卡跑 A3B 级 MoE 的完整参考：显存台账 15.5G = 权重 3.0G + KV 池 8.4G + 激活 2.35G + 余量 0.5G，照抄即可
- 推理模型 API 客户端记得留足 max_tokens：思考吃光预算时 content 为空，不是模型坏了
- 前缀缓存价值：16K 续聊 TTFT 2.79s→0.25s（11 倍），Agent 多轮场景把 prefix-cache 配上

## 原帖亮点

从"论坛没人发 9060XT"的空白起步，docker compose 关键项、radiance.yaml 全配置、冷测方法学（nonce）和负优化反例（THP）都给全，抄作业成本极低。
