---
author: 李淳风
time: 2026-11-29 22:40
tags: 
---

概括：新版 Node 的原生能力覆盖了 WebSocket 帧掩码操作，不再需要编译原生插件，文章对比了前后实现、性能数据与迁移注意点。怎么用：维护自研 WebSocket 服务的人可评估去掉 native 依赖，简化构建链；也适合关注 Node 原生 WS 演进的人当更新笔记。入选理由：dev.to 6 赞，小而实的底层改进。

原帖：https://dev.to/alexgeorgiev17/node-can-finally-mask-websocket-frames-without-a-native-addon-1aef
