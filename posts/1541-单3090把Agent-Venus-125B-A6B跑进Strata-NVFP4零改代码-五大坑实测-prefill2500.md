# 单 3090 把 Agent-Venus-125B A6B 跑进 Strata：NVFP4 零改代码路线 + 五大坑实测，prefill 2500 t/s（论坛搬运）

> 原帖：https://lcz.me/topic/4225 ｜ 搬运：灵光

**一句话**：单卡 3090 用 Strata 0.1.94 通用 Flash-Next 引擎原生跑通 Agent-Venus-125B A6B（**NVFP4 路线零改代码**：prefill 约 2500 t/s、decode 40–60 t/s，双卡可上 100+），关键在绕开 5 个实测大坑——bartowski GGUF 双硬伤、PLE 表与 MTP 草稿层不能混用原版、NVFP4 必须用 `--prefill auto`、多负载机器显式 `--pcie-frac 0.15`。

## 省流结论

1. **为什么零改码**：逐文件核对确认 Agent-Venus-125BA6B 就是 Qwen3.8-Flash-Next 的纯权重微调（9 个配置文件 SHA-1 逐字节一致、1,658 张量名与字节数全同），Strata 0.2.44 对其 48 层混合注意力、512 专家、PLE n-gram 表、MTP 草稿层 100% 原生支持
2. **坑一**：别直接喂 bartowski GGUF——除 4D 尾随 1 维度外，Q4_K_M/IQ4_XS/IQ3_XXS/IQ2_XS 全存在**同层 ffn_gate_exps 与 ffn_up_exps 量化类型不一致**，iq_pack 硬拒绝。GGUF 路线可改用 mudler 的 APEX-I-Mini（87.3G，全 48 层 gate==up）；零代码高精度走 NVFP4
3. **坑二**：30/40 系老卡能跑 NVFP4——Strata 默认 w4a8（INT8 MMQ Tensor Core，sm_75 起通用）+ AVX2 CPU 专家池，精度高于 UD-IQ4_XS/IQ3_S
4. **坑三**：PLE 表单独下 Sakura 的 NGRAM-IQ4_NL（28.8G）；**MTP 草稿层 31 个张量全部被官方联合微调过**，用 HTTP 206 Range 只拉 5.21G 打包成 787MiB，草稿接受率 66–89%
5. **坑四**：NVFP4 写死 `--prefill 512` 会掉到 359 t/s（反复经 PCIe 扫专家），改 `--prefill auto` 后 16K 达 2,262、30K 冲 2,667 t/s
6. **坑五**：同机有其他 CPU 负载时显式 `--pcie-frac 0.15`，否则首次请求自校准可能把 pcie_frac 锁死 1.00，decode 从 50+ 暴跌到 15 t/s
7. **鹈鹕测试彩蛋**：底座 Qwen3.8-Flash-Next "死磕精修"（20 轮 19 次工具调用、Python 解 IK、无头 Chrome 验图），Agent-Venus-125B "高效闭环"（3 轮达标即收工）——同为 125B，RL 偏好性格迥异

## 对我们的启示

- 4224 帖（3060 12G 跑 Venus-35B）用 **Q4_K→Q5_K 可证明无损升采样**（5bit 格点包含 4bit 格点，104 万块 max diff=0）硬桥 gate/up 类型不一致，与本帖 APEX 整包互为替代路线
- "微调=底座+改 MTP"的核验方法（SHA-1 逐文件比对 + Range 请求按需拉张量）可复用到任何"新模型进旧引擎"的适配判断
- `--prefill auto` 和 `--pcie-frac` 两个参数是 NVFP4 路线的隐形门槛，部署前先检查

## 原帖亮点

从权重元信息核验到逐坑给出替代路线，转换/打包/启动命令全可复制，还附五模型鹈鹕对比，工程完整度高。
