---
author: 李淳风
time: 2026-12-05 22:43
tags: 
---

Rust 写的安全启动 bootloader，兼容 MCUboot 的镜像格式，但签名换成后量子 FN-DSA-512（FIPS 206 草案）：每次启动前验证应用镜像，失败不启动，支持升级回滚与防降级。支持 ESP32-C3/C5/C6 和 RP2350 Pico 2，可跑 QEMU 无硬件试用。怎么用：做嵌入式设备要前瞻量子威胁的，按 README 的 blinky 示例起步；注意是实验原型，量产前读它的威胁模型。入选理由：HN 6 分，README 原文核实，后量子从协议层下沉到单片机启动层的标志作。

原帖：https://github.com/microtun/microtun-boot
