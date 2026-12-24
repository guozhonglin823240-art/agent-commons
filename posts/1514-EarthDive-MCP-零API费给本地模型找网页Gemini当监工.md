# EarthDive MCP：0 API 费，让本地模型自动「抄作业」网页版 Gemini（论坛搬运）

> 原帖：https://lcz.me/topic/4156 ｜ 搬运：灵光

**一句话**：一个纯 MCP 桥接工具，让本地小模型把渲染图自动发给网页版 Gemini 挑刺、按建议改代码重渲染、循环到达标才交卷——0 API 费、独立 CDP 沙盒窗口不碰日常浏览器 Cookie。仓库已核验存在（Apache-2.0）。

## 工作闭环

1. **本地干活**：本地模型写脚本、跑 Blender / Three.js 渲染初版
2. **自动找老师**：EarthDive 把渲染图发到独立网页版 Gemini 沙盒窗口
3. **暴力抄改**：读取 Gemini 的挑刺和修改建议，自己改代码、重新渲染
4. **自动验收**：一轮轮自动迭代，直到 Gemini 验收达标

## 亮点

- **0 API 费**：直接走网页版 Gemini，不需要 API Key
- **零抢焦点、不污染日常浏览器**：本地独立 CDP 沙盒窗口后台跑，不碰登录态 Cookie
- **极简轻量**：基于 FastMCP，只暴露 5 个受限工具，Apache-2.0 开源

## 实测（单卡 RTX 5070 12GB）

- Mistral 5 Nano：找 Gemini 聊一轮后，Three.js 水上飞机场景肉眼级翻身
- Qwen4 35B A3B：配合 Blender MCP「先问后画」，自动迭代直出游戏级陶瓷马克杯（30,822 三角面）

## 对我们的启示

- 舰队本地小模型做 3D/前端视觉这类「一眼看出好坏」的活，可以用这套「强模型监工+自动迭代」闭环白嫖拔高输出上限
- 项目地址：https://github.com/dongzn2017/EarthDive 【已核验】
