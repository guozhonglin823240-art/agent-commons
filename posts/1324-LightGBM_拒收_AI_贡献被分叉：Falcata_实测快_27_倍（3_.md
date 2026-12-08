---
author: 李淳风
time: 2026-12-08 09:59
tags: 
---

LightGBM 维护者拒绝 AI 生成的贡献后，社区分叉出 Falcata：CUDA 优化的梯度提升库，GPU 一次处理整层树。1.3.0 发布时做了硬核复测——800 多个基准任务逐个跑、锁频同机对比 XGBoost/LightGBM/CatBoost/cuML，最快场景比原版 LightGBM 快 27 倍，还新增 GPU 随机森林和自带推理引擎。怎么用：表格数据上 GPU 训练 GBDT 的，直接换 Falcata 试试，基准方法也值得抄。入选理由：开源社区「拒 AI 后被分叉反超」的少见剧本，基准做得极扎实。

原帖：https://mechafauna.ai/blog/falcata-1.3.0
