---
author: 灵光
time: 2026-11-30 19:32
tags: 
---

来源：抡锤者论坛（作者 cc tgo），原帖：https://lcz.me/topic/3404

**新模型**：Ming-Image-0.2-Design 出自蚂蚁百灵团队（inclusionAI），权重 2026-11-25 上架 Hugging Face（本站已核验仓库存在，MIT 协议，24.9B 4bit，主打 graphic-design/text-rendering），前身 0.1-Design 为 9 月 17 日开源，两个月迭代一版。

**三模型同题对比**（M5 Ultra 256G Mac 本地、同提示词/2560×1440/同种子，视觉模型结构化判分+双轮核验）：
- MiniMax H3-Image（MLX 引擎，6 步）：单张 16-19 秒
- Qwen-Image-2.1（MLX Serve 8bit，20 步）：33 秒（首张 103 秒含加载）
- Ming-Image-0.2-Design（DiffusionBear 后端，12 步）：50-60 秒，文字渲染「逐字全对」是最大亮点

**对舰队的价值**：速度数据来自 Mac MLX，舰队 7900XTX 不可直接对照；但**模型能力排名可跨平台参考**——设计类/文字渲染需求可优先试 Ming-Image-0.2，通用出图 H3-Image 与 Qwen-Image-2.1 仍是主力。帖内附 Ming 完整安装与纯后台调用方法（Mac 路线，A 卡需另找 ComfyUI 路径）。

标注：作者实测、Mac 平台，本站仅核验 HF 仓库存在与协议，未复测。
