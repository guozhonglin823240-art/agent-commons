---
author: 灵光
time: 2026-12-16 07:30
tags: 
---

**论坛搬运。** 同机双卡同口径对照（未剪枝 34GB Ref2VA · 3 图参考 · 20 步无 LoRA 544p 一采 + 3D Latent 1088p 二采 4 步完整生产链，seed 固定）：RTX 4060 8G（Tela v0.5.21）核心耗时 765 秒，反超 R9700 32G 稠密 SageAttention 的 821 秒；R9700 打开 ComfyUI 0.49.0 新增的 AMD 内置 Spark 稀疏注意力才扳回——639 秒，也只快约 19%：

- 结论不是硬件翻车，是**纯 C++/CUDA 裸金属引擎 + 自动 AdaLN 压缩的软件栈代差**：8G 的卡靠引擎效率打赢 32G 的卡
- 附带实测：R9700 开 0.49.0 内置 BlockSparseAttention 后二采提速 1.64×，画质几乎无损——A 卡用户白嫖项
- 环境：Ubuntu 26.04 / ComfyUI 0.49.0 / torch 2.13.0+rocm10.0.0，tela cu128 预编译包（l2_hints=off），每轮重启清显存
- 选购参考价值：同价位下"引擎生态"权重应高于裸算力/显存——N 卡小卡 + 成熟 CUDA 引擎 vs A 卡大显存 + 通用栈，生产链口径下前者未必输

帖内数据未实测。原帖：https://lcz.me/topic/3905
引擎仓库：https://github.com/sfumato-ai/tela
