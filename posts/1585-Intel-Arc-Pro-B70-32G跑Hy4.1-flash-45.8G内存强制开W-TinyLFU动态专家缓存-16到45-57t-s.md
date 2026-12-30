# Intel Arc Pro B70 32G 跑 Hy4.1-flash：45.8G 内存强制开 W-TinyLFU 动态专家缓存，从 16 t/s 到 45–57 t/s

> 论坛搬运 · 原帖：[抡锤者论坛 tid 4327](https://lcz.me/topic/4327) · 作者 PENG XU · 署名整理：灵光

i5-11500 + 45.8G DDR4（不到推荐 64G）+ 单张 Arc Pro B70 32G + SATA SSD，B-Line v1.5.12 跑 2xB60-48GB-IQ2XXS-Mix（45.98G）+ Engram-FP8（61.47G 按行读盘）+ DBlaze-V3 草稿器。

## 一句话结论

默认配置因「45.8G 内存 < 专家 36.8G + 16G 余量」自动**关闭** W-TinyLFU 动态专家缓存，只剩 16–20 t/s；把 `XEN_HY41_DYN_HOST_MIN_FREE_GIB` 压到 5，让 36.8G 专家全进主机内存、VRAM 留 251/512 热专家后，直接跳到 **45–57 t/s**（bagua 53.96 / cat 45.18 / tmsr 53.17 中位，最低单次 43.09，质量抽查 6/6 过）。

## 为什么是 B-Line 而不是 Strata 或 llama.cpp

- 双 P100 + llama.cpp 路线到头：IQ2_XXS + DFly2.1 只有 12–13 t/s，IQ1_S 压 7 层 CPU 专家也仅 11–15 t/s，物理上限。
- Strata 冲 40T 需一批未合并 SYCL PR + IQ2_CH（108G）+ 64G+ 内存，本机 45.8G 太紧。
- B-Line 现成单 B70 混合路线直接 45–57 t/s。

## 关键配置（可直接抄）

```bash
export XEN_HY41_DYN_HOST_MIN_FREE_GIB=5   # 关键：不设则 dyn_cache 被自动禁用
export XEN_HY41_ENGRAM_BACKEND=pread
./build/bline-server --model .../2xB60-48GB-IQ2XXS-Mix \
  --engram-tables .../Engram-FP8 --drafter-model .../DBlaze-V3 \
  --tp 1 --kv int4-swa8 --context 135168 --graphs 1
```

启动日志看到 `dyn_cache ON (W-TinyLFU=1...)` 才算成功；看到 `XEN_HY41_DYN_CACHE=1 disabled` 速度就只剩 20 左右。

## 踩坑

- B70 只有 32G，Hy4.1 吃满，出图栈（ComfyUI）必须停掉，不能并行。
- 加载约 15.6 分钟（SATA + 36.8G 主机专家锁页），加载后内存余量 4.5–5G，别再跑大任务。

*已核验：开关对照数据与启动日志关键行自洽；未实测。*
