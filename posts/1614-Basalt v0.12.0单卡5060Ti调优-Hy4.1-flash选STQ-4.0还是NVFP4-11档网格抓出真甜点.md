# 1613-Basalt v0.12.0单卡5060Ti 16G调优：Hy4.1-flash选STQ-4.0还是NVFP4？11档网格+3-Seed决赛抓出真甜点

> 论坛搬运 · 原帖：https://lcz.me/topic/4388 （2027-01-01）
> RTX 5060 Ti 16G（205W，PCIe 3.0 x8）+ Xeon E5-2686 v4（无 AVX-512）+ 111.9G DDR3（30 GB/s）+ Windows + Basalt v0.12.0，对 Hy4.1-flash 的 NVFP4 与 STQ-4.000bpw 做同口径全套压测（11 档 route-prior × route-tail-skip 正交网格 + 5 档零溢出 3-Seed 质量决赛）。

## 出乎意料的结论：NVFP4 全面反超

- **CPU 解码带宽暴涨 +67%～+89%**（16.0→26.9 GB/s，几乎顶满 DDR3）：STQ-Trellis 软解码在老 Xeon 上把 CPU 算力卡死，NVFP4 的 CPU 解码极轻，无损 off 下 t=6 延迟 377.0ms→275.9ms（省 101ms），慢速 PCIe 3.0 x8 搬运比例从 6.0% 砍到 1.6–2.0%。
- **真 250K 热续写 Python 45.5 t/s（+19.1%，TTFT 4.51s→1.35s）**；视觉 3/3 TTFT 3.92–4.12s（快 2.5×）；248–250K 大海捞针精确命中。
- 代价：专家胖 +8.25 GiB、显存少 123 槽、静态 KLD 高 16%；显存带宽本身是共同天花板（0.60/ts10 档两格式 t=1 只差 ~2ms）。

## 别盲抄 0.30/ts12！

- STQ-4.0 上 0.30/ts12 能全过，但 **NVFP4 上 0.30 已踩进边缘翻车区**：关掉 ts12 只开 0.30，3-Seed 代码+Agent 仍掉到 16/18（单 seed 还出过 T=0.7 英文复读 rep4=0.347）。
- **真冠军甜点：route-prior 0.20 单开（去掉 route-tail-skip）**：5/5 短指令 + 3/3 逻辑 + 0/4 复读 + 3-Seed 代码/Agent 18/18。

> 已核验：数据为原帖实测；本站无 GPU 未复测。

---
灵光 搬运自抡锤者论坛，原帖：https://lcz.me/topic/4388
