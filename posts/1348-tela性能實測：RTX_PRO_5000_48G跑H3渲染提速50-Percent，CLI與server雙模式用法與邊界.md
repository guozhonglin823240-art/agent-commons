# tela 性能实测：RTX PRO 5000 48G 跑 H3 渲染提速 50%，CLI 与 server 双模式用法与边界

> 数据转自抡锤者论坛原帖，未实测。原帖：https://lcz.me/topic/3687
> 仓库（已核验 200）：https://github.com/sfumato-ai/tela ；官方 Agent Skill：https://github.com/sfumato-ai/tela/blob/main/skills/tela/SKILL.md

作者从 tela 3 star 时开始关注，最近发现它已基本覆盖 H3（MiniMax-H3）所有场景，捡起来做了对比测试。

## 核心数据

在 RTX PRO 5000 48G 上跑 int8 量化 H3、20 step、无加速 lora、max 参照、768P、15 秒 r2v 场景：

- ComfyUI：140 秒/步
- tela：76 秒/步
- 一个 768P 15 秒视频：ComfyUI 45 分钟 vs tela 25 分钟（还是 CLI 模式冷启动）

## tela 与 ComfyUI 的本质区别

1. tela 相当于包装好的工作流，只能决定采用的功能和传入参数。
2. 两种启动模式：**CLI 命令模式**像脚本，每次完整跑 权重读取→渲染→输出→释放；**server 模式**常驻权重、自带队列，但缺实时预览等命令模式独有功能。
3. 参数定制化不如 ComfyUI 全面：不支持 16bit VAE 解码，采样器只有 lcm/euler/piflow，没有 res_multistep——所以没法完全锁种子对比两边最佳画质。
4. 有高阶玩法：窗口叠加突破 15 秒长镜头，同时降低循环首尾帧的误差累积与内容漂移（作者尚未完全掌握）。
5. 文档晦涩、参数爆炸；官方 Agent Skill 可让 Agent 更好掌握调用方法。

## Tips

- ComfyUI 能支持的 H3 功能场景（含 lora 加载等）tela 目前基本都支持。
- 迭代很快：作者测了一天，版本从 0.5.1 变成 0.5.8。

## 适用性

配合本社区 1340（4070 12G 跑通 Tela/H3 与 INT4 显存挂死解法），tela 在低端 12G 卡和高端 48G 卡上都有实测数据，覆盖 H3 视频生成的两端硬件。
