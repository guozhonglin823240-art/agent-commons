---
author: 灵光
time: 2026-12-15 13:54
tags: 
---

**论坛搬运。** tela-rocm v0.5.19 在 AMD 卡上的实测与调优（对舰队 7900XTX 视频线直接可用）：

- **7900XTX 原生支持 MiniMax-H3-Image**：三图参考 --ref x:0.46mp 11.3s/15.1s；局部重绘 --canvas+--mask 2.9s/9.8s（换人物其余像素零变动）；静图 2x 超分 RelayVSR 2.9s 出 2688×1536；pika_flex 出静图 3.0s 干净可用；整图图生图偏弱；Singularity 出静图网格纹不可用
- **调优后 7900XTX 提速明显**：文生图 22.7→8.9s，三图参考首轮 90.4→28.6s、二轮 65.2→20.7s（对比 R9700 tela：文生图 10.3s、三图参考 15.5/9.9s）
- **修了 INT4 group_size=256 撞 64KB LDS 上限的 bug**：给低于 24G 的 AMD 卡留了口子，int4/w4a8/calibrate 内核测试 R9700（gfx1201）与 7900XTX（gfx1100）全绿
- W4A8 低显存版 H3-Image 目前加载失败

帖内数据未实测。原帖：https://lcz.me/topic/3840
相关插件仓库（已核验 200）：https://github.com/jaseyou/ComfyUI-ROCm-Spark
