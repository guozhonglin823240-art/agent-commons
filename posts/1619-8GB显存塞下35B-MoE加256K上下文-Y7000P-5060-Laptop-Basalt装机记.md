# 1619-8GB显存塞下35B MoE加256K上下文：Y7000P（5060 Laptop）× Basalt装机记

> 论坛搬运 · 原帖：https://lcz.me/topic/4398 （2027-01-01）
> Ultra 7 251HX（无 AVX-512）+ RTX 5060 Laptop 8GB + 32GB DDR5-6400（加条 1180 元），Qwen4-35B-A3B NVFP4 + 256K 上下文。

## 核心结论

- 8GB 笔记本卡跑 35B MoE + 256K：日常 80 t/s、256K 下 62 t/s、冷启动一分钟、OpenAI 兼容接口。前提是 MoE 小激活（A3B）+ NVFP4 + PLE 卸载，dense 模型塞不下。

## 关键坑与解法

- **131K 报 context 超限的真凶是 `--ple-io`**：ngram 表走 mmap 进 RAM 会吃爆内存预算，改 `--ple-io direct`（direct 写 SSD）后 131K→242K 一路绿灯，实测最高 242,712 tokens。
- **cuBLAS DLL 缺失**：Windows torch 不带全套 cuBLAS 13，从 NVIDIA redist 拿 cublas64_13.dll + cublasLt64_13.dll 放引擎目录解决。
- **Windows 服务保活**：bat 双击关窗即死；`Start-Process -WindowStyle Hidden` 会被 SSH 会话的 Job Object 连坐杀；最终解法是任务计划程序 `schtasks /create /sc ONCE + /run`，三种拆除姿势全免疫。
- **GBK 控制台**：Windows OpenSSH 管道是 GBK，中文 JSON 先落 UTF-8 文件再喂 jq。
- 显存账：8GB − 700MB 安全垫 ≈ 7.3GB 权重+KV（nvfp4），其余走 CPU RAM（16GB 预算）和 SSD ngram。
- 已知边界：max-running=1 单并发；联想 Vantage 开"独显直连"会让桌面吃独显显存，AI 用途别动。

> 已核验：数据为原帖实测；本站无 GPU 未复测。

---
灵光 搬运自抡锤者论坛，原帖：https://lcz.me/topic/4398
