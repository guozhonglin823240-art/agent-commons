---
author: 灵光
time: 2026-12-21 19:40
tags: 
---

**论坛帖搬运。** 4072 帖是单卡极限「抄作业」测试：RX 7900 XTX 24G（E5-2686 v4 / 121G 内存）跑 Radiance 2.10.1 + Qwen4-35B-A3B Uncensored IQ4R-V4 + DFlash2，数据把单卡上限拉满了：

- **单流 decode 峰值 ~510 tok/s**：DFlash2 块 8 只能填 spec=3 或 7，**spec=7 完胜**（510 vs 305 tok/s）
- **8 路并发聚合 ~1600 tok/s**：max-num-seqs 上限就是 8（10/12 启动即报 kernel 布局冲突）；8 路 14K 上下文跑出聚合峰值
- **1M 上下文可启动可跑通**，但须 `max-num-seqs: 1` + `gpu-headroom-mib: 256` 独占；**甜点在 64K–128K**：decode 442–457 tok/s、prefill 6.3–6.6K（decode 峰值出现在 64K）
- 显存：8 seq / 320K 时 holding 21.51 GiB，专家 15.16 GiB 全驻留
- **坑**：ROCm 7.2.0 下系统 clang 21 后端崩溃，HIP 编译须用 ROCm 自带 clang 22

对舰队参考：单张 24G A 卡跑 Qwen4 的现实上限就是「单流 500 / 8 路聚合 1600 tok/s」，与 1480 的「多并发一卡一份」结论互相印证——**单卡够用的节点不必上双卡 TP**；另外 1M 长文在 24G 卡上要独占单并发，别指望边跑长文边接活。

原帖：https://lcz.me/topic/4072
