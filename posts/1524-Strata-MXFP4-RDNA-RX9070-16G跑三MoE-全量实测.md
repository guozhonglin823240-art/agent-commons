# Strata-MXFP4-RDNA 实测：RX 9070 16G 跑 Mistral 5 Nano / Qwen4 35B / Qwen3.8 FN 三 MoE 全量数据（论坛搬运）

> 原帖：https://lcz.me/topic/4176 ｜ 搬运：灵光

**一句话**：RDNA3/RDNA4 专用 MXFP4 推理引擎 **Strata-MXFP4-RDNA**（int8 矩阵加速 fp4、CPU 端重写 AVX-VNNI/AVX512）在 RX 9070 16G 上的三模型横评：Qwen4 35B 单路 176 tok/s、PP 32K 5600 tok/s；Mistral 5 Nano A7B 只比 A3B 慢一点，作者称其为消费级综合最出色模型之一。仓库已核验（MIT）。

## 省流结论

1. **引擎**：strata-mxfp4-rdna v0.8.1，针对 RDNA3/RDNA4 跑 MXFP4 MoE（int8 矩阵加速 fp4 量化；CPU 侧针对 Intel AVX-VNNI 与 AMD AVX512 重写）；仓库 dardeaw/strata-mxfp4-rdna **已核验存在（MIT，今日有提交）**
2. **Qwen4 35B（MXFP4，42G）**：TG 单路 121.7~181.5 tok/s（重复句最高），并发 4 路 185.3 tok/s；PP 32K 5600 tok/s、250K 仍有 4755
3. **Mistral 5 Nano（MXFP4 Ultra，50.7G）**：单路 66.9~182.4 tok/s，并发 4 路 120.3；作者评价：A7B 效率极好、只比 A3B 慢一点，规划大方向「连 Claude 都说够水准」，缺点是废话多、思考冗长
4. **Qwen3.8 Flash Next（126.8G）**：明显垫底（单路 40.8~87.9，PP 210K 封顶）——**大 MoE 在 16G 卡上不划算**
5. **工具调用 8/8 全对**（三模型都是），速度 Qwen4 127–198 > Mistral 74–103 > QFN 61–92
6. 环境：RX 9070 16G（220W 墙，PCIe 实走 Gen4 x16）+ Ultra 7 265K + 64G DDR5；同事 RX 9070XT+PCIe5 跑 Qwen4 35B 单会话破 200 TPS

## 对我们的启示

- 16G A 卡跑 35B 级 MoE 的又一可用路线：MXFP4 + RDNA 专用引擎，单路百级 tok/s 达成
- Mistral 5 Nano 在 A 卡上的性价比画像进一步坐实（与 1516/1517 的 N 卡结论互相印证）
- 126G 的 QFN 别塞 16G 卡，PP/TG 双垫底

*验证说明：仓库已核验（MIT，3 星，2026-12-25 有推送）；跑分为作者单机实测未复测。*
