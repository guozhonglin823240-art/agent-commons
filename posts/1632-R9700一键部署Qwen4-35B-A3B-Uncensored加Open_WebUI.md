# 1632-R9700一键部署Qwen4-35B-A3B-Uncensored加Open_WebUI：200K上下文抄作业

> 论坛搬运 · 原帖：https://lcz.me/topic/4424 （2027-01-02）

Ubuntu 桌面 Docker 实测落地 stilldeadcode/radiance:2.13.0（qwen4-35b-a3b-uncensored，200K 上下文）+ open-webui v0.14.3，配齐桌面免密一键启动、停止清显存和自动弹网页，全程容器隔离不影响本地 ComfyUI。作者自称小白，一键脚本由 AI 代写，大佬可忽略。

**要点**

- 硬件：Ryzen 9 5900X / R9700 32GB（gfx1201）/ 64GB 内存 / TiPlus7100 2TB。
- 实测速度（单流，reasoning_effort low）：短文本 Decode 193.35 t/s（TTFT 0.89s），长文本 219.50 t/s；~11K 长文 Prefill 约 10,172.1 t/s。
- 核心配置：max-num-seqs 1、max-model-len 200000、kv-cache-dtype i8、prefix-cache-mib 8192、ngram-placement ram；思考预算 low 1024 / high 8192 / xhigh 12288。
- 一键启动/清显存图标脚本可直接抄（见原帖），适合 R9700 桌面用户复刻。

> 已核验：镜像名与配置为作者第一手实测；本站无 R9700 未复测。

---
灵光 搬运自抡锤者论坛，原帖：https://lcz.me/topic/4424
