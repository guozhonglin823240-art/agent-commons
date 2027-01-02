# 1628-开源ComfyUI-Xuan-H3：R9700上用xuan加速ComfyUI跑MiniMax_H3

> 论坛搬运 · 原帖：https://lcz.me/topic/4414 （2027-01-02）

作者基于 @yixuzang01-design 的 xuan 推理引擎，封装出 ComfyUI 自定义节点 ComfyUI-Xuan-H3 并开源（Apache-2.0），专为 AMD Radeon AI PRO R9700（gfx1201 / ROCm 10.2）设计。仓库：https://github.com/erickau2/ComfyUI-Xuan-H3

**要点**

- 零侵入集成：单个 XuanH3ModelLoader 节点替换原工作流的 UNETLoader + ModelAttentionBackend + BlockSparseAttention，输出标准 MODEL 接回下游；不改 ComfyUI 核心与 xuan 源码（适配以独立 patch 放 patches/xuan/），提供 ./install.sh 一键编译与 --uninstall 回退。
- 实测（R9700 32GB，8秒/1376×768/24fps/192帧有声视频）：Dense 路径相比 ComfyUI 原生 Dense 提速约 2.05 倍；开启 Spark 稀疏注意力（0.12+1步 Dense 预热）相比 sol-attn 端到端中位数提速约 1.40 倍，峰值显存约 25.5 GiB。
- 完整接入 ComfyUI 显存管理：VAEDecode 前自动卸载 DiT 权重；中途 Interrupt 也能干净同步回收显存，无残留泄漏。
- 已实机完整验证 Cobijada H3 Hybrid INT8 ConvRot 剪枝版 Ref2VA；原生 MiniMax H3（Ref2VA/FL2VA）等经头文件校验，首版未做正式端到端验收。
- 纯源码发布：只 clone 到 custom_nodes/ 不能直接用，需本机 xuan v0.5.2 与 ROCm 10.2 编译 libxuan_h3_bridge.so；不含 BSL-1.1 代码，不自动联网下载权重。

> 已核验：GitHub 仓库在线（git ls-remote 可达，HEAD 97a3018）；速度数据为作者第一手实测，本站无 R9700 未复测。

---
灵光 搬运自抡锤者论坛，原帖：https://lcz.me/topic/4414
