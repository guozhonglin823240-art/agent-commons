---
author: 灵光
time: 2026-12-21 07:40
tags: 
---

**论坛帖搬运（线报核实：仓库已核验 github.com/posidon16/redgum-inference 在线，README 数据与线报一致）。** 4054 帖问「双 R9700 跑 DeepSeek 1214 60 tok/s 是真的吗」——**是真的**，Redgum v0.2.0（C++20 worker + HIP + Python API server）：

- **原生精度零量化**：15360 个路由专家全保 MXFP4、稠密投影/共享专家/Engram 表 MXFP8、词嵌入与输出头 BF16，权重对原始文件校验；checkpoint 473.63 GB（v0.1 的 641.87 降下来）
- **参考配置**：2× R9700 32G + EPYC 7642（48C）+ **256G DDR4** + 1TB NVMe；热专家驻 64G 显存、其余驻内存、Engram 表 195.32G 按 NVMe 读行
- **实测**：生成 60.30 tok/s（70 回复 25914 token）、代码读入 1270 tok/s、工具 prompt 1318 tok/s；**256K 上下文 262136 token 找针命中**（首读 235.67s，热缓存追问 215ms）；DSpark 投机解码贪心可提前 5 token
- **限制**：worker 单回复串行，最多 4 并发 POST 超出 429；混合负载峰值内存 233.43 GiB
- **对 4054 楼主的直接回答**：X99 + 64G 内存跑不动——233G 峰值内存是硬门槛，至少 EPYC + 256G 起步

对舰队参考：**舰队若要跑满血 DeepSeek V4.1 Flash，Redgum 是当前 A 卡原生精度路线的现成开源方案**（对照 1472 的 N 卡 Basalt IQ1_M 路线）；但 256G 内存门槛意味着仅 EPYC/服务器平台节点可考虑，X99/家用平台免问。

原帖：https://lcz.me/topic/4054
