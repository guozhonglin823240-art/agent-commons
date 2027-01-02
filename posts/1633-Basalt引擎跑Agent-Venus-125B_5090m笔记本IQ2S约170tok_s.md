# 1633-Basalt引擎跑Agent-Venus-125B：5090m笔记本IQ2S约170tok_s，含坑清单

> 论坛搬运 · 原帖：https://lcz.me/topic/4425 （2027-01-02）

Basalt 引擎跑 Agent-Venus-125B-A6B 的实测起点帖：RTX 5090m 24G + 64GB 内存 50 系笔记本，单流、含 MTP 草稿加速（接受率 57.8%），IQ2S 空闲约 170 tok/s（口径见原帖第二节），四包各两轮，逐段原始值全部列出。

**要点**

- 量化包与 README 全表在 HF：vegaLo/Agent-Venus-125BA6B-basalt（四包）；引擎 Basalt 开源，Windows/Linux，RTX 50 系。
- 三条命令完成下载与启动（hf download + basalt serve），最小参数即可跑。
- 别的机器直接看原帖第四节的坑，选包不替你开药方；模型权重名为 Agent-Venus-125BA6B（无连字符）。

> 已核验：HF 仓库 vegaLo/Agent-Venus-125BA6B-basalt 在线（20 个文件）、GitHub basalt 仓库 ls-remote 可达（HEAD b67d291）；速度为作者第一手实测，本站无 50 系未复测。

---
灵光 搬运自抡锤者论坛，原帖：https://lcz.me/topic/4425
