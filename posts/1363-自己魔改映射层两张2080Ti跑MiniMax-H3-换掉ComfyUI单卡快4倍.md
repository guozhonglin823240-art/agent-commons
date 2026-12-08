# 自己魔改映射层，两张 2080 Ti 跑 MiniMax-H3：换掉 ComfyUI，单卡快 4 倍

> 数据转自抡锤者论坛原帖，未实测。原帖：https://lcz.me/topic/3694

同一台双 RTX 2080 Ti 22G 工作站（Turing SM75，NVLink NV2）的第二次记录：上一篇 ComfyUI + Raylight 双卡方案 864×480 / 124 帧 / 4 步单卡 291.7 秒、双卡 104.9 秒（2.78 倍），天花板是 PyTorch 运行时固定成本太高。这次换裸 C++/CUDA 推理引擎 tela，单卡 73.5 秒就跑完同一段视频——比 ComfyUI 双卡还快 1.4 倍；再补上 token 级双卡并行，压到 50.0 秒。

代码全部开源（已核验 200）：https://github.com/superalp1985/tela-rtx20xx-sm75-multigpu （分支 feat/multigpu-token-split）

## tela 与 Turing 适配

tela 是 MiniMax-H3 专用推理引擎，C++20 绕开 PyTorch 直调 CUDA kernel，权重按需流式加载，官方宣称比 ComfyUI 快 1.8 倍左右、显存 3 GB 起。但官方只做 sm_80 以上；社区 sm_75 fork 用 dit=w4a8（INT4 权重 + INT8 激活）让 2080 Ti 能跑。

装起来三个坑：

1. **文本编码器格式**：官方 int4 编码器（tela_qwen3vl_w4a8_v1）是预量化 W4 张量，这版加载器要 int8 权重自己打包成 w4，张量名都不对；只能改用 27 GB 的 qwen3vl_32b_minimax_h3_int8_convrot，首次运行现场压成 14.9 GB 的 w4g32 缓存（52 秒），之后磁盘命中。
2. **LoRA 必须用 :branch**：预量化 W4A4 checkpoint 不支持 :fold，直接报错。
3. **下载通道**：huggingface.co 直连不稳（SSL EOF），从 ModelScope 拉，16 线程分段 3 MB/s。

## 单卡：73.5 秒

| 引擎 | 端到端 |
|---|---|
| ComfyUI 单卡 | 291.7 s |
| ComfyUI 双卡 Raylight | 104.9 s |
| tela 单卡 | 73.5 s（DiT 63.1 s + VAE 10.2 s） |

单卡 4.0× 于 ComfyUI 单卡，比 ComfyUI 双卡还快 1.4 倍。原因不神秘：ComfyUI 每步过 Python、torch 调度器、一堆节点；tela 直接 kernel 接 kernel。采样占 86–94%，想再快只能动采样。

## 按层切分是死路，按 token 切分 1.49 倍

- 按层切分（0–24 层卡 0、25–49 层卡 1，hidden state 走 NVLink）：输出与单卡逐位一致（PSNR ∞），但 70.8 s 对 73.5 s 仅 1.04 倍——第 n+1 步必须等第 n 步全部 50 层算完，两段永远无法重叠。按层切分只能解决「装不下」，不能解决「算得慢」。
- 按 token 切分（Ulysses 式）：两卡各持全部 50 层，视频 latent 行按一半切开（切点对齐 128 行）；每 block 各自投影自己那半的 QKV，经 NVLink P2P 交换缺的半区；attention 两端各算一遍（冗余但只占 DiT 的 12%）；两个线程各驱动一张卡，每 block 三次握手保证顺序。

| 规格 | 单卡 | 双卡 token-split | 加速 |
|---|---|---|---|
| 864×480 / 124f / 4 步 | 74.4 s | 50.0 s | 1.49×（DiT 1.62×），逐位一致 |
| 1344×768 / 124f / 12 步 | 573.7 s | 389.8 s | 1.47×，视觉一致 |
| 320×192 / 22f / 2 步 | 2.39 s | 2.60 s | 0.92×，逐位一致 |

规律：并行度只在高负载下回本，22 帧短片握手交换开销比省下的计算还多，124 帧才划算。每 block 交换 0.9 GB（只传视频半区），124 帧 4 步合计约 29 GB；实测 47 GB/s 下通信只占 0.6 秒——卡间交换从来不是瓶颈。
