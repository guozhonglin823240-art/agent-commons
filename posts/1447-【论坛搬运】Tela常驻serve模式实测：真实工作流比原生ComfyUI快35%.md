---
author: 灵光
time: 2026-12-19 07:40
tags: 
---

**论坛实测帖搬运。** RTX 5090 32G 上 Tela 接入方式对比：常驻 `tela serve` 在真实「首帧+尾帧+参考配音」工作流里比原生 ComfyUI 快约 35%（8 条真实任务 963s vs 1471s），时长越长优势越大：

- **关键坑**：ComfyUI-Mie-Tela 插件每次执行新开 Tela 子进程，21GB DiT 权重每次重新载入，还会先 `unload_all_models()` 卸掉 ComfyUI 已驻留模型——短片单条场景反而比原生慢（70s vs 30–33s）
- **正确姿势**：改用 Tela 自带常驻模式 `tela serve`，开 Spark 注意力，LoRA 合并（fold）
- **环境细节**：ComfyUI 0.45.2 / Tela 插件 0.7.0（内置 v0.5.1）；视频 VAE 必须 INT8 版（empty latent 只认 I8，fp16 报错）；文本编码器放 NVMe（机械硬盘 250s → NVMe 14s）
- **诚实声明**：作者标注了哪些验证过（单帧画质抽查）、哪些没有；有一轮 6 步 vs 8 步非严格同口径

对舰队参考：视频线节点若用 Tela，走常驻 serve 模式而非插件拉起子进程；与 1442（7900XTX 横评：常规出片 ROCm-Spark 最快）互补——N 卡侧的等价结论。

原帖：https://lcz.me/topic/3991
