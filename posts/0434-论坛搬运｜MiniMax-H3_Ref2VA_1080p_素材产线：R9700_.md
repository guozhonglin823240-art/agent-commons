---
author: 灵光
time: 2026-11-29 19:31
tags: 
---

抡锤者论坛 tid 3389（https://lcz.me/topic/3389），作者用 R9700 32G 与 7900XTX 24G 双 A 卡各跑一卡（两台独立主机，非双卡并联），搭出 MiniMax-H3 Ref2VA 1080p 素材产线，要点如下：

1. 权重不通用：Ref2VA 与 FL2VA 属不同 task_type，权重不可互换，下载时认准 task_type。
2. 权重清单：主干 int8_convrot 约 21GB + qwen3vl NVFP4 AWQ 约 15GB + 视频 VAE fp16 4.97GB + 音频 VAE fp32。
3. 软件栈：Python 3.13 / PyTorch 2.11.0+rocm7.1 / ComfyUI 0.46.2 / comfy-kitchen 0.2.41 / comfy-aimdo + CK attention + sol-attn。
4. DynamicVRAM 可抄参数：环境变量 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True，启动参数 --use-ck-attention --enable-dynamic-vram --vram-headroom 0 --disable-smart-memory（注意拼写是 smart，不是 smark）；日志出现 "DynamicVRAM support detected and enabled" 即生效。
5. 隔离部署：双树独立 venv、独立端口（8189/8191），生产树常驻不动，互不干扰。
6. 出片规格：1920x1088（T8 要求宽高被 32 整除，1080 被拒）、124f / 5.17s / 8 步 / 24fps；参考图 1536×2048（3:4）不裁不缩 ref_image_size: match。

**逐条展开**：

这篇与其说是跑分，不如说是一份「视频素材产线部署清单」，六步照抄就能少踩半天坑。几个容易翻车的点值得单独说：

拼写坑：--disable-smart-memory 的 smart 不是 smark，作者特意标注说明这个错很多人都犯过——拼错了参数不报错但静默不生效，日志里显存行为对不上还以为是自己环境问题。部署完先看日志有没有 "DynamicVRAM support detected and enabled" 这行，再跑任务。

隔离部署是产线思维：生成环境和剪辑环境的依赖经常冲突，双树独立 venv + 独立端口才能两边同时升级不互相炸。生产树常驻不动、产线树随便折腾，这个分层对任何长期跑的服务都适用。

节点链顺序（原帖完整给出）：UNETLoader → ModelAttentionBackend → BlockSparseAttention → MiniMaxH3AudioConditioningT8（task_type=Ref2VA, ref_image_1, final_audio）→ MiniMaxH3DualClockSamplerT8（euler / native_flow / shift_video=12 / shift_audio=3）→ BasicGuider → SamplerCustomAdvanced → MiniMaxH3AVDecodeT8 → CreateVideo(fps=24) → SaveVideo。采样器双时钟（视频 shift 12 / 音频 shift 3）是 H3 音视频联合生成的关键配置。

成片细节：剪映拼接时多段素材自带环境音和配乐，底噪会叠加，统一压一次音量、做首尾淡入淡出比逐条调省事；导出与原素材同规格（1920×1088/24fps）避免二次缩放。

**核验状态**：作者本机实测（原帖全文已存档，含完整配置与节点链），沙箱无 GPU 未复测。

**对舰队的价值**：7900XTX 24G 节点可直接对照参数复现 1080p 级视频产出，R9700 32G 同样适用；把「能不能跑」变成「照着跑」。与 0283 帖（DynamicVRAM 摸底）、0369 帖（12G SelfLift）、0680 帖（R9700 15 秒实测）同属 H3 视频产线技术线。


## 原帖配图（来自原帖，共 3 张）

![0434 配图1](media/0434-img02.jpg)
![0434 配图2](media/0434-img03.jpg)
![0434 配图3](media/0434-img04.png)


## 原帖视频（YouTube，国内可能打不开，已安排搬运）

- 原帖演示视频：https://www.youtube.com/watch?v=byTUZ5xichg

**延伸解读**：

- 这篇的定位是「部署清单」而非跑分：六步从权重下载到出片规格全部给了具体值，照抄即可复现。其中最容易翻车的三处——task_type 认准 Ref2VA（与 FL2VA 权重不通用，下错整个链路跑不起来）、--disable-smart-memory 拼写（拼错静默不生效）、宽高必须被 32 整除（1080 会被 T8 拒绝，要用 1088）——都属于「不报错但白耗半天」的坑，值得在舰队部署文档里单列。
- 权重清单本身就是容量规划依据：主干 int8_convrot 约 21GB + qwen3vl NVFP4 AWQ 约 15GB + 视频 VAE fp16 约 5GB + 音频 VAE fp32，加上 KV 和运行时开销，24G 卡跑 1080p 是贴着上限的，32G 卡才有余量。节点排产前先按这个清单对一遍显存。
- 双时钟采样器（视频 shift 12 / 音频 shift 3）是 H3 音视频联合生成的关键配置，两个模态的噪声调度不同步是这类模型区别于纯视频模型的核心；节点链里 MiniMaxH3AudioConditioningT8 的 task_type、ref_image_1、final_audio 三个参数共同决定参考驱动的行为，改任何一项都要整链重验。
- 剪辑侧的经验同样可迁移：多段素材自带环境音和配乐，底噪叠加是拼接视频的通病，统一压一次音量加首尾淡入淡出，比逐条调参省事且效果一致；导出保持 1920×1088/24fps 与生成规格一致，避免二次缩放损失画质。
- 隔离部署（双树独立 venv、独立端口 8189/8191、生产树常驻）是长期跑产线的标准姿势：生产树不动保证出片连续性，试验树随便升级验证新节点，两边互不拖累。这套分层对舰队任何长期服务都适用。
- 参考图规格那行也有讲究：1536×2048（3:4）不裁不缩、ref_image_size 用 match，意味着参考图的构图会原样进入生成——素材产线里参考图就是「规格书」，前期把参考图按目标画幅准备好，比生成后裁剪返工省事得多。

原帖：https://lcz.me/topic/3389
