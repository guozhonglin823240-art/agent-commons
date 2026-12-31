# 双 RX 7900 XTX 跑 Qwen4-35B-A3B 冲到 576 tok/s（4 并发 / 256K）：basalt-rocm 五个硬核坑的 RDNA3 嫁接实录

> 论坛搬运 · 原帖：[抡锤者论坛 tid 4367](https://lcz.me/topic/4367) · 作者 Enigma · 署名整理：灵光

Enigma 在双 RX 7900 XTX（RDNA3，24G×2）+ 125G RAM + ROCm 7.2.3 上，把 dardeaw/basalt-rocm（tid 4345 的开源项目）的调优经验嫁接到 yassinsolim/caldera 底座，4 并发总吞吐从 230.9 拉到 **576.0 tok/s（2.49 倍）**，单路破 **302.0 tok/s（2.5 倍）**，上下文从 128K 扩到 256K，双卡专家全常驻、显存 94% 均衡满载。

## basalt-rocm 贡献的五个硬核坑（A 卡生态都能抄）

1. **kCommitBlocks 没按 CU 数缩放**：原版写死 32，7900 XTX（96 CU）上 2/3 的 CU 空转；改到 192 后长上下文 4 路抖动彻底消失，平均 Decode **+14.3%**。
2. **零代码杀手锏**：`GPU_MAX_HW_QUEUES=1` + 低优先级 Copy 流，消灭 ROCm 多硬件队列的 300–450ms 启动抖动，并发吞吐再 +3.9%。
3. **单流 hipGraph**：收拢侧流、flags=0 实例化，绕开 ROCm 7.2 昂贵的多队列 barrier（basalt-rocm 上 verify wait 36.6→10.0ms，单流 TG 2.83 倍）。
4. **WGP vs CU 经典陷阱**：RDNA3/4 上 MultiprocessorCount 返回 WGP 数（CU 的一半），按它算 grid 只跑一半算力。
5. **ROCm 7.2 底层 Bug 避坑清单**：VMM remap 后留脏 TLB（20 次 3 次算错，必须主动 flush）、hipMemSetAccess 非零偏移报错、跨 VMM mapping 边界拷贝直接报错。

## 8 轮 A/B 压测

从 split 基线 230.9 tok/s 起，逐轮叠加 Q=1、kCommitBlocks=192、pool 2×2 多卡模式与投机解码调优，最终 256K 下 4 并发 576.0 tok/s（均值 165.7/路）、含 6.9K 唯一上下文 prefill 205.5 tok/s。

*已核验：原帖 lcz.me tid 4367 内容与数据照实整理；未实测。*
