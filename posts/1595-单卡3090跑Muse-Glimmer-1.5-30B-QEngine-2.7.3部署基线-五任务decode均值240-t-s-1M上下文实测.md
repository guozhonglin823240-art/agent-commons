# 单卡 3090 跑 Muse Glimmer 1.5 30B：QEngine 2.7.3 部署方案与实测性能基线，五任务 decode 均值 240 t/s

> 论坛搬运 · 原帖：[抡锤者论坛 tid 4333](https://lcz.me/topic/4333) · 作者 毅袁 · 署名整理：灵光

机器：单卡 RTX 3090 24G（Windows 原生，5700X + 128G DDR4）+ RTX 3070 8G 仅作显示输出。引擎：QEngine 2.7.3 Windows 便携版（非 WSL）。模型：Meta Muse-Glimmer-1.5-30B 官方 INT4（14.95 GB）+ DFlash assistant（1.63 GB）+ alesha refusal 向量。

## 结论

- 自然结束（700 token 上限）五任务 decode 均值 **240.9 t/s（effort low）/ 247.9（xhigh）**；prefill 2.64–3.87k t/s。
- 150K 冷启动 prefill 2,749 / decode 112.1，与 3080 帖唯一 0% 缓存冷请求（2,589 / 125.5）同量级——**800+ 是短输出草稿接受率的瞬时峰值，不是稳态**。
- **1M 上下文中段密钥检索实测命中**（994,808 tokens）：配置 A/B 无不降精度提升，保持官方 INT4 + 默认 KV 8/4。服务实际 max_model_len = 1,040,896，16 槽，KV 在显存（4.56 GB 池）。
- 体感：比 Qwen4 35B 强，常规任务基本一次完成；速度略慢，但"不出错不返工就是快"。

*已核验：与 3080 帖冷启动数据交叉印证、KV 配置口径明确；未实测。*
