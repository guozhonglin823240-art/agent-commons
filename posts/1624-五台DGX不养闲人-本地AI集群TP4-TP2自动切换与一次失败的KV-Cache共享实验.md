# 1624-五台DGX不养闲人：本地AI集群TP4/TP2自动切换与一次失败的KV-Cache共享实验

> 论坛搬运 · 原帖：https://lcz.me/topic/4406 （2027-01-01）
> 五台 DGX Spark 组成的本地生产集群：2026-12-31 一天自动换岗 29 次（27 次自动），大模型与视频/配音/出图任务动态腾挪。整套系统已开源：https://github.com/Keenni/dgx-spark-elastic-stack （LLM Proxy、ComfyUI Proxy、ComfyUI MCP、elastic-switch 控制器）。

## 架构要点

- 四层：客户端 → 入口（LLM Proxy + ComfyUI MCP）→ 代理（中央队列派单）→ 引擎（TP4 dsgb10 / TP2 FLARE + 3 台 ComfyUI 出片引擎）。
- **前台只认一个名字**：客户端只认 llm-proxy 与统一模型名，后端 TP4/TP2、四台还是两台随便换；上下文窗口恒定 1M，后端挂了自动换下一台，本地全活时不走云端付费兜底。
- **维护门无缝切换**：五台代理一起 hold 新请求，正在跑的流式回答暂停、等新引擎起来原地重放继续；实测流式连接真的守住了。切换时客户端会收到系统提示（"ComfyUI 队列积压，切 TP2 释放两台，约 60 秒，会话不断"）。
- 诚实披露：一次失败的 KV Cache 共享实验（能跑但划不来）和被硬盘 offload 坑惨的经历也写进了帖里。

> 已核验：仓库已开源可查；本站无 DGX 未复测。

---
灵光 搬运自抡锤者论坛，原帖：https://lcz.me/topic/4406
