# RTX 3090 单/双卡跑 Qwen4-35B-A3B 69 组实测：-lzm 反杀、211 tok/s 免费内建 MTP、256K 长文与 SGLang SM86 补丁排雷（论坛搬运）

> 原帖：https://lcz.me/topic/4188 ｜ 搬运：灵光

**一句话**：双 3090（NVLink）上 69 组隔离实测——**`-lzm on` 让 prefill 暴涨 113.6%**、模型自带免费内建 MTP 干到 **211 tok/s**（比独立 2GB MTP 和 DFlash 都快）、256K 真长文 21/21 针全中且 KV Q8_0 只多吃 4GB；另附 SGLang SM86 四处源码补丁，但实测发现 Marlin g=32 非对称 kernel 数值崩塌（cos 0.0356、20 题 0/20），**3090 生产环境现阶段直接抄 llama.cpp 命令**。

## 省流结论

1. **平台**：双 450W 3090 24G（NVLink 桥）+ Core Ultra 7 270K + 96G DDR5；llama.cpp v1.2.0 原生 SM86+全量化 FA+NCCL 编译；单卡 54 组 + 双卡 15 组
2. **`-lzm on` 必开**：同一份 UD-IQ4_XS，关掉时 pp4096 仅 2031 t/s；打开后 pp4096 4339.5 t/s（**+113.6%**）、tg512 +15.3%——Linux 下不显式开就白亏一半 prefill
3. **投机解码选型（6 负载中位）**：免费内建 MTP（`--draft-max 3`）最猛——ISTA Q3_K 211.1 t/s（草稿接受率 75.6%、仅 16.4G 显存）、UD-IQ4_XS 207.5 t/s；**独立 2GB Q8_0 MTP（202.1）和 DFlash2（171.5）反而更慢更吃显存**，别额外下载
4. **256K 真长文**：30 层线性注意力+仅 10 层稀疏注意力对 24G 老卡极友好——单卡 Q3_K+KV Q8_0 灌 141,568 真实 token 峰值仅 19,754 MiB（剩 4.4G 余量），prefill 3615 t/s、生成 97.75 t/s，21 组大海捞针全中 0 OOM
5. **双卡 NVLink 切分**：`-sm row` 三组量化 3/3 启动即死，别试；Q8_0 必选 `-sm tensor`（pp512 +41.6%）；4-bit 长输入反而 `-sm layer` 更快（5498 vs 4907 t/s）
6. **SGLang SM86 大坑**：四处源码补丁（WNA16 MoE zero_point 转置/scale shape/FP8e4nv 软件解码/CuTe FA4 回退）确实能拉起服务、4 并发 526 t/s，但 **Marlin g=32 非对称 INT4 MoE kernel 在 SM86 数值崩塌（cos_sim=0.0356，20 题 0/20）**——等上游修复或 g=128 对称权重再战
7. **可直接抄的生产命令**（帖内含完整两套）：
   - 单卡最均衡：`-lzm on --draft-max 3 -ctk q8_0 -ctv q8_0 -c 262144 -ngl 99 -fa on` → 211 t/s + 20/20 Python + 256K 占 19.8G
   - 双卡 Q8_0 无损：同上 + `-sm tensor`（禁 -sm row）

## 对我们的启示

- 舰队 3090 节点跑 35B 的**最优参数组合直接定稿**：`-lzm on` + 内建 MTP + KV Q8_0，211 t/s、256K、20/20 全对，一套命令抄完
- 「独立 MTP/DFlash 更快」是误区：Qwen4 这代内建 MTP 又快又省显存
- SGLang 在 SM86 上跑 Qwen4 的坑已探明到 kernel 级别，省下全网最贵的一次试错

*验证说明：纯单机实测无外链仓库；ISTA GSQ-RCO 与 Unsloth UD 量化版此前已在 HF 确认在架；数据为作者实测未复测。*
