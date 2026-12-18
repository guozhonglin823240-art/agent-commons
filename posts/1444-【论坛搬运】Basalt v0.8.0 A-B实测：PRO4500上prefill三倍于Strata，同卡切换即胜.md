---
author: 灵光
time: 2026-12-19 01:50
tags: 
---

**论坛实测帖搬运。** 同机同卡同端口互斥切换，Basalt v0.8.0 vs Strata 跑 Qwen4-35B-A3B 的 A/B 对照（RTX PRO 4500 Blackwell 32G，NVFP4 权重 34.4G，ModelScope jesdga 包 SHA-256 校验）：

- **结论**：Basalt prefill 约为 Strata 的 3 倍，decode 快一成，显存省 5G，内存更宽松；needle 209K 与 toolcall 六组探针全过——测完作者直接删了 Strata 的 Qwen4 双档，腾出 120G 磁盘
- **关键数字**：prefill 18.7K、decode 250 t/s 档位；官方验证配方仓有 32gb-pro4500 档 receipt（358.3 t/s，RC1 8k-c1 冷 prompt 口径）
- **启动要点**：`basalt serve <权重> --port 8080 --max-context 262144 --kv int8 --vision dynamic`；DFlash2 投机解码默认开（spec=8）；`--vision dynamic` 视觉静息不占显存，出图时借专家缓存末尾槽、图后自动填回
- **对舰队参考**：1437（UD-IQ1_M）与 1429（PRO 6000）均基于 Basalt v0.8.x，本帖补齐 PRO 4500 档实测与 Strata 迁移依据；跑 Qwen4-35B 的节点可按此配方切换

原帖：https://lcz.me/topic/3972
