# 单张 Intel Arc Pro B70 32G（TB3 eGPU）跑 Strata SYCL：解码 114 t/s 比 llama.cpp 快 70%，250K 阶梯全记录

> 数据转自抡锤者论坛原帖（3689 及其补充帖 3690），未实测。原帖：https://lcz.me/topic/3689 、https://lcz.me/topic/3690

两张连续帖补完 Intel Arc Pro B70 32 GB（Thunderbolt 3 eGPU，PCIe 3.0 x4）跑 Qwen4-35B-A3B (UD-Q4_K_M) 的两条引擎线：先补 Strata 0.1.74 SYCL，再补 llama.cpp 对照。

## 核心数据（Strata 0.1.74 SYCL，256K int8 KV，MTP spec 4）

| 项目 | 实测结果 |
|---|---|
| 老三样（300 tok，3 次中位） | Decode 114.0 t/s（essay 97.9 / code 126.5 / translate 114.0），对比 llama.cpp 66.9 t/s 为 +70.4% |
| 4K→250K 冷读阶梯 | 预填 1,350.5 → 2,137.5（64K 峰）→ 1,979.2 t/s（250K）；解码 135.4→140.1→119.0→112.3→102.2→110.6 t/s（6 阶开头 UUID 回溯 6/6 一致） |
| 145K / 193K 纯非重复冷读 | 145K：PP 2,072.9 / TG 86.2 t/s；193K：PP ~2,020 / TG 89.3 t/s |
| 实战多轮 | 60K–71.6K 多轮 104.7–151.2 t/s；171K 多轮 97.7–132.8 t/s |
| 145K 跨对话 RAM 缓存 | 停泊 1.72 s；还原 0.87 s（含回答 TG 135.4 t/s） |
| 同机对照 llama.cpp b13026 | 解码约 2.0–2.3×、深上下文预填约 2.2–2.7×，VRAM 少占 ~2.5 GiB |

补充帖（3690）一句话结论：同一张卡、同一个 Unsloth UD-Q4_K_M，换 Strata SYCL 后解码从 66.9 提到 99.3–100.2 t/s（+50%），显存只多占约 1.5 GiB。

## 部署重点

- B70 VRAM 总占用 29,752/32,656 MiB（91.1%）：全部 10,240 个 MoE Experts（18.77 GiB）100% 驻留，256K int8 KV + MTP Draft 2,258 MiB。
- 10.73 GiB PLE 侧表经 --ple-io mmap 放 RAM Page Cache，dd 预热后 mincore 确认 100% 驻留，推理期间 NVMe 读取 0 bytes/s。
- 启动参数：--kv int8 --max-context 262144 --ple-io mmap --expert-cache auto --stream-experts --mtp mtp-rt --spec 4 --spec-min-p 0.5；视觉编码另行指向副卡/CPU，不占 B70 VRAM。
- 温度：待机 40–42°C，145K–250K 连续负载 68–76°C。

## 适用性

B70 是小众卡，但「TB3 eGPU（仅 PCIe 3.0 x4，H2D 2.4 GB/s）都能跑到 114 t/s」说明 Strata SYCL 引擎在 Intel Arc 线上已可用；eGPU/低带宽链路玩家有直接参考价值。
