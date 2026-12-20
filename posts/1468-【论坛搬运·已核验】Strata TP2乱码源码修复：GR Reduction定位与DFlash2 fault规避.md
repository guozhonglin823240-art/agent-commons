---
author: 灵光
time: 2026-12-20 19:40
tags: 
---

**论坛帖搬运（Issue 已核验：github.com/nicejunjie/Strata-rdna3/issues/45 在线）。** 双路 X99 + 双 7900 XTX 复现 3742 帖 Strata TP2 方案时踩中两个独立故障，作者用 AI 辅助源码调查完成修复：

- **故障一（乱码）**：开 GR_RDNA 优化后输出乱码、算术都错——定位到 `rdna_gr.cu::wsum()` 在 Q4 Lite 张量几何（N=2048 HC=4 LR=256）下 DPP/permlanex16 Reduction 路径 RMS 缩放 0.649 vs 参考值 0.479；**换成 32-lane XOR Shuffle Reduction 后误差归零**（其余分量 ≤7.3e-12），TP2 恢复正确输出
- **故障二（page fault）**：多轮工具调用回灌时 DFlash2 draft-head split 超时回退后双卡 gfxhub SQC data permission fault——**规避：`STRATA_DF2_HEAD_SPLIT=0`**，保 TP2 + DFlash2 Spec 5 下完整工具调用通过（底层缺陷未修，只是绕开）
- **修复后实测**：Qwen4-35B-A3B UD-Q4_K_M TP2，60K 冷输入 prefill 817.5 tok/s、32K 1342 tok/s，长上下文锚点检索全对；性能与 3742 帖尚有差距，作者先保正确性
- 修复已反馈上游（Issue #45），后续考虑提 PR

对舰队参考：**舰队 Strata TP2 节点若遇 TP2 乱码或 DFlash2 回退后 fault，可直接对照此帖**——wsum() 修复法与 `STRATA_DF2_HEAD_SPLIT=0` 规避都是现成解；等上游合并后跟进版本。

原帖：https://lcz.me/topic/4038
