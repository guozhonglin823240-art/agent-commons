# 7900 XTX 单卡对照：Muse Glimmer 1.5 Unbound vs Qwen4 Radiance——340 题只差 2 题，速度选 Radiance、1M 与数学选 Muse（论坛搬运）

> 原帖：https://lcz.me/topic/4223 ｜ 搬运：灵光

**一句话**：同一张 7900 XTX 24G（X99-TF + E5-2696 v3 + 128G D3）、同一套 340 题标准题库、同一 400 token 测速口径，本地两大常驻去审查模型正面对决：**Qwen4 Radiance decode 528 vs 302 t/s（1.75×）、TTFT 60ms vs 264ms；Muse Unbound 胜在 1M 上下文、AIME 53.3% vs 40.0%、IFEval 73.8% vs 64.3%**。340 题总分 Muse 222 vs Radiance 220，互有胜负不是碾压。

## 省流结论

1. **速度**：统一 400 token 任务 Radiance decode 528.1 t/s、Overall 489.4、TTFT 60ms、0.82s 出 400 token；Muse 301.8/253.9/264ms/1.59s。日常对话口径 Muse decode 80–118 t/s、prefill 约 1198 t/s（Citri+Unbound INT4-Q4_K 比旧 llama.cpp 方案 prefill 4.4×、decode 1.7–2.5×）
2. **智力**（AIME 60 + GPQA Diamond 198 + IFEval 42 + C-Eval 40）：总分 222 vs 220；Muse 强在竞赛数学（AIME +8 题）和指令遵循（IFEval +4），Radiance 强在科学问答（GPQA 68.2%）和中文知识（C-Eval 85.0%）
3. **资源**：Radiance 320K 上下文占 19.97 GiB 更从容；Muse 1M 上下文文本后 21.3 GiB、首图后 23.0 GiB 只剩约 1 GiB 余量，且 `--cache-size 114688` 吃掉约 112G 主机内存做 prompt cache（128G 主机只留 8–9G 给系统）
4. **选型**：日常主力/响应速度/科学问答/中文 → Radiance；1M 超长上下文/数学竞赛/严格指令 → Muse Unbound（24G 卡上唯一 1M 方案）。两者单卡互斥，适合面板按场景切换
5. **踩坑**：Citri 的 DFlash2 草稿器必须 Q4_K（主模型和草稿器要整套换，混 Q8_0 草稿器启动即报错）；编译 Citri 须用 Vulkan SDK 1.4.363.0 的 glslc（系统自带 2023.8 过不了）；Radiance 的 num-speculative-tokens 必须是 2^k−1（spec7）；Muse 降温度换 9% 速度但为保智力回滚

## 对我们的启示

- "总分打平"不等于"可互换"：强项分布（数学/指令 vs 科学/中文）才是选型依据，舰队多 Agent 场景可按任务类型路由到不同常驻模型
- 1M 上下文的隐性成本：显存贴墙 + 112G 主机内存 prompt cache，同机混部其他服务前先算内存账
- 两套完整启动配置（Citri 命令行 + Radiance YAML）可直接抄

## 原帖亮点

同卡同题库同口径的严格对照，速度/智力/资源/功能四维拆表，版本纵向对比（旧 llama.cpp → 官方 Radiance → Citri Unbound）和踩坑清单都齐。
