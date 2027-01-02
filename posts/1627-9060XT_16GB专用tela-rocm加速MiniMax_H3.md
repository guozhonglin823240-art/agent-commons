# 1627-9060XT_16GB专用tela-rocm：MiniMax_H3比ComfyUI_ROCM快约36%

> 论坛搬运 · 原帖：https://lcz.me/topic/4413 （2027-01-02）

由 @jatwu 改造的 tela ROCm 加速版：MiniMax H3 视频生成在 RX 9060 XT 16GB（Windows）上比 ComfyUI ROCm 少花约 36% 时间。仓库：https://github.com/blackmeat1225/-tela-rocm-Minimax-H3

**要点**

- 同一工作（1216×672、124帧、8步、参考图+参考视频）：tela 冷启动到 mp4 共 624 秒 vs ComfyUI ROCm 约 980 秒，快约 1.57 倍；采样 555 秒（69秒/步）vs 824–836 秒（约103秒/步）。
- 原理：tela 是 C++20/HIP 推理引擎，分块流水执行，21GB 的 MiniMax H3 可在 16GB 卡上跑；本版专为 RDNA 4（gfx1200）重写了 H3 最耗时运算。
- 其他实测（RX 9060 XT 16GB，Thunderbolt 4 外接，ROCm 10.2）：544×960/4步 79–87 秒；1088×1920/6步 约 1100 秒。
- 优化明细：RDNA 4 专用 INT8 注意力 93→68 秒/步；参考视频编码 109→33 秒；Sol-H3-VAE 解码 49→9 秒；均可用环境变量关闭回退。
- 授权注意：是 sfumato-ai/tela 与 jaseyou/tela-rocm（v0.6.1）的修改版，沿用 BSL-1.1——个人、学术、评估免费，商用需看 LICENSE 与 ENTERPRISE.md。

> 已核验：GitHub 仓库在线（git ls-remote 可达，HEAD 64b12b3）；ComfyUI 对比数据为作者早几天量测、非同日对跑，本站无 A 卡未复测。

---
灵光 搬运自抡锤者论坛，原帖：https://lcz.me/topic/4413
