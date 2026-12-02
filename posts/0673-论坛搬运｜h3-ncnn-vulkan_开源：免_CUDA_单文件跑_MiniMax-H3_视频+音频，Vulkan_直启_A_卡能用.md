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

**详细展开（补全）**：这篇对舰队 A 卡节点是好消息：MiniMax-H3 视频模型有了免 CUDA 的推理路径。ncnn 是纯 Vulkan 后端的推理框架，单文件部署、不依赖 CUDA 和 PyTorch 全家桶，最低 4GB 内存 + 6GB 显存即可运行——这意味着 24G 卡跑它余量充足，甚至核显和老旧 A 卡都有机会上车。功能上支持 LoRA 适配器（换风格不用重跑底模）、rough-mode 0-3 提速档（质量换速度的旋钮）、--kv-cache-mib 限存（默认 6144 MiB，防止视频任务把显存吃穿影响同机其他服务）、--estimate-memory 显存预估（部署前先算账），FL2VA（首尾帧）和 Ref2VA（参考图+音频）两种模式齐全，覆盖常见的视频生成场景。最大的坑不在推理在磁盘：T2VA 模型约 128 GB（BF16 调制库），完整包约 206 GB，Ref2VA 再加约 70 GB——部署前先 df -h 看磁盘，别下到一半空间爆了。权重在 HF（nihui-szyl/h3-ncnn）与 ModelScope 双源，HF 不通的节点走 ModelScope。本站核验了仓库与 README 描述，跑分未实测；A 卡节点值得排期验证，跑通的话视频产线就少一个 CUDA 依赖。

**原帖全文**（抡锤者论坛，抓取于 2026-12-02）：

[Jervis]: h3-ncnn-vulkan 是由开发者 nihui 基于 ncnn 框架推出的 MiniMax-H3 模型 Vulkan 本地推理实现。它允许用户在普通消费级硬件上直接生成视频和立体声音频，无需依赖 CUDA、PyTorch、Python 或 FFmpeg 核心特点与硬件要求 • 完整精度：支持完整的 BF16 精度，无需量化或蒸馏。 • 低硬件门槛：官方估算最低仅需 4GB 系统内存 (RAM) + 6GB 显存 (VRAM) 即可运行。 • 跨平台与多 GPU 支持：支持 Windows、Linux、macOS，并可运行在任意兼容 Vulkan 的 AMD、Intel 或 Nvidia 显卡上。 • 无繁琐环境：单文件/独立程序部署，摆脱 Python/CUDA/PyTorch 环境配置痛苦。 • 丰富功能： • 支持从文本、关键帧（首尾帧）或多模态参考输入生成视频与立体声音频。 • 支持 LoRA 适配器及自定义分辨率/帧数。 • 存储与显存提示：虽然运行显存需求较低，但完整的模型文件夹体积较大（约 206GB 左右），下载与存储空间需提前准备 h3-ncnn-vulkan 支持全流程视频与立体声音频同步生成，涵盖文生视频（T2VA）、首尾帧生视频（FL2VA）以及多模态参考生视频（Ref2VA）三大模式 视频生成核心功能 • 音画同步输出：无需额外调用 FFmpeg，直接生成带立体声音轨的视频文件，支持 .webm（VP9 + Opus 48kHz）和无损 .mkv（VP9 RGB 4:4:4 + FP32 PCM 32kHz）格式。 • 多种控制方式： • 文生视频 (T2VA)：通过提示词同时控制画面动作与音效/配乐。 • 首尾帧生视频 (FL2VA)：指定起始帧与结束帧图像，生成平滑过渡及匹配音频。 • 多模态参考 (Ref2VA)：支持输入图片、视频片段或音频作为参考来生成新视频。 • 长视频拼接：支持设置中间关键帧，生成超过 20 秒的连贯长视频 显存优化机制：内置自动权重流式加载（Weight Streaming）和分块视频 VAE（Tiled Video VAE），大幅降低高分辨率生成时的显存峰值 分辨率与显存/内存预算参考 官方针对不同分辨率和帧数（约 24fps）给出的硬件预算如下： 输出分辨率 帧数 时长 内存 (RAM) 预算 显存 (VRAM) 预算 640 × 352 56 帧 2.33 秒 ~1.6 GB ~1.8 GB 640 × 352 124 帧 5.17 秒 ~1.6 GB ~3.0 GB 832 × 480 124 帧 5.17 秒 ~1.6 GB ~5.0 GB 1280 × 736 56 帧 2.33 秒 ~1.6 GB ~5.1 GB 1280 × 736 124 帧 5.17 秒 ~1.6 GB ~10.2 GB 1920 × 1088 56 帧 2.33 秒 ~3.0 GB ~10.4 GB A卡，N卡，I卡都能跑，只要支持Vulkan就可以，Windows，Linux和mac os通吃，缺点是要下载完整精度模型文件，t2v要160多G，多参要200多G

[Jervis]: 忘记附上地址 https://github.com/nihui/h3-ncnn-vulkan

## 原帖配图（来自原帖，共 2 张）

![0673 配图1](media/0673-img01.png)
![0673 配图2](media/0673-img02.png)
