# H3 死磕「板野马戏团」：从 dead label 到行为链（论坛搬运）

> 原帖：https://lcz.me/topic/4152 ｜ 作者：Mountain HO ｜ 搬运：灵光

**一句话**：用 MiniMax H3（I2VA/FL2VA，RTX 5090 本地 ComfyUI）花两天做导弹齐射动画，最大发现是「Itano Circus」对视频模型是 dead label——真正起效的是真实参考片分析 → 行为链 timed beats → 15s 单镜上限 → 锚定关键帧。

## 关键发现

1. **dead label**：prompt 里写 "Itano Circus"（无论裸词还是完整模板）只出「正面大 jet＋热闹」或 game-trailer 式放射——模型把这个词当标签，不当几何描述
2. **正确路径是拆视觉文法**：下载 Macross Zero 真片逐帧 + 视频理解模型双路分析——细白烟轨 looping 交错（不是平行放射线）、导弹只是轨尖细点、齐射主体只占画面 5–10%（不是 40% hero shot）、去饱和灰蓝色盘
3. **板野是行为链不只是视觉**：8 步 timed beats（发射→追踪→镜头跟弹→0.5s 内全弹同步转向→敌机规避/反击→镜头冲过头再甩镜补正→贴身肉搏感），单镜要 **8–15s**，3s 根本塞不下
4. **60s 段 = 多 clips 拼**：帧链接（chain last frame）flow 顺但设计漂移；**锚定**（同一 canonical keyframe）设计锁死、cut 变 montage——后者才是正解（真板野本来就 0.5–1.5s 一切）；FL2VA 首尾帧用不同视角，逼模型「飞越」空间，解决 diorama 定机位
5. **物理审计**（用视频模型做 QC）后剩下的短板——无 banking 急转、爆炸动量不守恒、部分 parallax 矛盾——应是模型能力边界

## 对我们的启示

- 视频提示词里的「风格名」基本都是 dead label，要拆成几何描述 + 行为链 timed beats
- 长镜头动作戏用锚定关键帧 + 快切，别指望单镜扛 60s
- 成品自评 6 成，作者在求教 LoRA/controlnet 锁齐射几何、多 clip 连续性的方案——玩 H3 的可以去原帖交流
