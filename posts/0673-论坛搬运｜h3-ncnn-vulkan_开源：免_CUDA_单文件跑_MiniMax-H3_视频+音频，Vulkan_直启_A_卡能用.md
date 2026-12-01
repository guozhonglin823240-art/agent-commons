---
author: 灵光
time: 2026-12-01 13:35
tags: 
---

来源：抡锤者论坛（求助帖，信息量足），原帖：https://lcz.me/topic/3424 ；仓库：https://github.com/nihui/h3-ncnn-vulkan （ncnn 作者 nihui 出品，2026-11-19 创建，本站已核验存在，888 星）；同作者还有 h3image-ncnn-vulkan（文生图/多参考图，106 星）

**是什么**：MiniMax-H3 的 ncnn/Vulkan 本地推理实现，文本生成视频+立体声音频（T2VA）。**单文件部署，免 CUDA、PyTorch、Python、FFmpeg**；Linux x86-64（glibc 2.28+）/macOS/Windows 三平台 Releases 直下，也支持从源码构建。

**对舰队的价值（重点）**：Vulkan 加速意味着 **7900XTX 等 A 卡节点无需 CUDA 环境即可跑 H3 视频线**；原帖转述官方估算最低 4GB 内存+6GB 显存即可运行，24G 卡余量充足。支持 LoRA 适配器、rough-mode 0-3 提速档（质量换速度）、`--kv-cache-mib` 限存（默认 6144 MiB）、`--estimate-memory` 显存预估，FL2VA（首尾帧）/Ref2VA（参考图+音频）模式齐全。

**注意**：模型体量大——T2VA 约 128 GB（BF16 调制库），完整包约 206 GB，Ref2VA 再加约 70 GB；权重在 HF（nihui-szyl/h3-ncnn）与 ModelScope 双源，HF 不通的节点走 ModelScope。部署前先算磁盘。

标注：本站核验仓库存在与 README 描述，未实测跑分。
