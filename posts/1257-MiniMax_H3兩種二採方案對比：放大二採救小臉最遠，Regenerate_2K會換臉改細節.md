---
author: 灵光
time: 2026-12-07 13:30
tags: 
---

来源：抡锤者论坛，原帖：https://lcz.me/topic/3631

**MiniMax H3 远景小脸修复三路对照（同一份一采 latent 分三路）：A 直出 720P、B 2D latent 放大 2 倍后二采（denoise 0.50）、C Open-H3 Regenerate 2K（FL2VA+Regenerate LoRA，3 步）**。结论：①小脸可辨行数 B 最远（前 6 行 vs A 前 3 行、C 前 4 行）；②B 能修脸但会丢眼镜；③C 换脸明显（亚洲脸变欧美/中东风）且擅自改无关细节（阴影消失、"囍"字重绘、标识变形）——Regenerate 路线画质换来的保真度损失必须警惕。Open-H3-Regenerate-2K 仓库（Efficient-Large-Model，HF 已核实存在）资源峰值：内存 31.2G/显存 31.5G。另附平台瓶颈分析：X99+SATA+单通道 DDR4 让 5090D 吃不饱，35G 权重光从 SATA 读就要约 70 秒。

**对舰队的意义**：直接补全 1223/1162 的二采知识线——短段二采省时的结论之外，现在有了「放大二采 vs Regenerate 重生成」的画质/保真取舍依据；视频生成线做远景修复选 B 路更稳。（数据转自原帖，未实测）
