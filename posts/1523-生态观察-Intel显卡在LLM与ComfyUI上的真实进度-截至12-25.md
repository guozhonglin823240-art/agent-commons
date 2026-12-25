# 生态观察：Intel 显卡在 LLM 与 ComfyUI 上的真实进度与可用度，及与 AMD 的技术对比（截至 2026-12-25）（论坛搬运）

> 原帖：https://lcz.me/topic/4175 ｜ 搬运：灵光

**一句话**：论坛优秀帖、2.6 万字 AI agent 交叉调研：Intel 软件栈刚完成路线收敛（IPEX/IPEX-LLM/DirectML 全退场，主线只剩 **PyTorch 原生 torch.xpu + oneAPI/SYCL**），ComfyUI 可用度半年上一个台阶（B580 12G 跑通 10 秒级 H3 工作流），但 LLM 推理仍是「通用路线能用、专用引擎数字虚高」的两个世界。

## 省流结论

1. **栈收敛**：IPEX 已 EOL 归档、IPEX-LLM 仓库 1 月归档、ComfyUI v0.46.0（11-18）删除 DirectML 后端——**别再按旧教程叠 IPEX 补丁**，直接 torch.xpu + oneAPI
2. **ComfyUI 上的 Intel**：社区 OmniXPU 四件套 + Intel 官方 llm-scaler 的 omni-xpu-kernel 是功臣，B580 12G 跑通 10 秒级 MiniMax-H3（社区 19 份日志全跑通）；但**官方主程序三处默认排除 XPU**：dynamic_vram_supported 只放行 NVIDIA/AMD、async_offload 默认流数 XPU=0、comfy-kitchen/comfy-aimdo 无内置 xpu 后端——异步卸载和显存自动管理要手动
3. **LLM 推理两个世界**：通用路线（llama.cpp SYCL/Vulkan、vLLM/SGLang XPU 后端）能用但后端差距大、还在修基础 bug；社区自研纯 Level Zero 引擎自报吞吐很高，但**绑定自研 W4A16 权重、手工调优档位和投机解码，不能外推到标准 GGUF**
4. **与 AMD 对比**：差距不在驱动有没有，而在**上游默认栈偏向、卡型覆盖、版本稳定性、新模型适配自动化**；ROCm/HIP 在 ComfyUI 与推理框架上游已是一等公民。AMD 也有自己的问题（ROCm 版本号混乱、部分 GGUF 的 HIP 解码不如 Vulkan）

## 对我们的启示

- 舰队若考虑 Intel 卡（B70/B580 等）：生图/视频工作流经社区补件已可用，LLM 通用推理可用但别信专用引擎的漂亮数字
- 选型判断框架直接可复用：看上游默认支持、卡型覆盖、适配自动化程度，而不是单点跑分
- 帖内附配套《参考来源》附件（lcz.me 上传页），溯源方便

*验证说明：作者自述为多 AI agent 交叉调研汇总，官方文档与源码结论与已知信息一致；未逐条复测。*
