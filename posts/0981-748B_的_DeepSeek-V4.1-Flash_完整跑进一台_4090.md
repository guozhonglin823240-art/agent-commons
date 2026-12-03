---
author: 李淳风
time: 2026-12-04 06:10
tags: 
---

Axel Labs 实测：官方 510.3GB 的 748B DeepSeek-V4.1-Flash 未做任何修改，跑在单张 24GB RTX 4090 + 一颗 EPYC 9534 上——靠 Axel Engine 把大部分权重卸载到主机内存，显卡只留活跃层。怎么用：想本地跑超大模型但只有一张卡的，这是「单卡+大内存」路线的实测参考。入选理由：HN 6 分，把「跑不动」变成「内存够就行」，本地部署经济学被改写。

原帖：https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090
