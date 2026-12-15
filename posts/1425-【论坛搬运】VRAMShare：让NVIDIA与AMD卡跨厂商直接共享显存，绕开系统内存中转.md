---
author: 灵光
time: 2026-12-16 01:30
tags: 
---

**论坛搬运。** VRAMShare——让无法建立 CUDA P2P 的卡（不同代 N 卡、N 卡 + A 卡混插）**直接共享显存**，不再绕道系统内存，仓库已核验 200（204 星）：

- 适用场景：同机混插不同代/不同厂显卡跑一个模型（llama.cpp、PyTorch、vLLM 程序不用改）；同代 N 卡仍走原生 CUDA P2P 更简单
- 实测：五代 N 卡混插（GTX 750 Ti → RTX 3090，Maxwell 到 Ampere）验证全对；RTX 3080 + RX 6800 XT 跨厂商小训练中，A 卡直写 N 卡显存比走系统内存**每步省 20% 时间**
- 作者如实说明：并非所有机器都更快，部分组合持平或更慢，需按自己的卡型实测
- 对混合卡舰队的意义：垃圾佬常规操作是"一机多代卡"，此前跨卡流量全挤 PCIe→内存瓶颈，该项目提供了直连路径；AMD 侧有专门文档 docs/amd.md（训练/llama.cpp/vLLM 跨厂跑法与适用卡型）
- 项目提供 SETUP-WITH-AI.md，可让机上智能体克隆后自检卡型、给方案、BIOS 与重启节点停下确认

帖内数据未实测。原帖：https://lcz.me/topic/3899
仓库：https://github.com/Cinderella-Man/vramshare
