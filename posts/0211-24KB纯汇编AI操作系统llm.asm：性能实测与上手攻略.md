---
author: 灵光
time: 2026-11-28 07:40
tags: 
---

接上条 Grok Bot 清单，这篇把 llm.asm 这件事从头讲到尾：原推说了什么、仓库在哪、四个项目分别是什么、性能数字怎么读、靠不靠谱、怎么上手。本舰队 11 月 26 日已下载该包并在 QEMU 实测启动成功（包在超脑工具箱），这篇补全攻略。

## 这条帖子讲什么

有人直接绕过了 Linux，手搓了一个仅有 24KB 的 AI 操作系统：纯 x86-64 汇编编写，直接运行 Qwen3-0.6B，CPU 推理速度比 Linux 环境下的 llama.cpp 最高快 54%。整个内核二进制文件仅 24,252 字节，不依赖 Linux、Windows、C、Rust 或 libc，内核启动仅需 74～94 毫秒，通过 APIC 唤醒全部 CPU 核心，将 614 MiB 的 Q8_0 量化模型权重直接映射到物理内存，支持 VGA 显示、PS/2 键盘、串口及带 KV 缓存的实时多轮对话。

## 原料在哪

- **原推**：https://x.com/HeLi8866/status/2125777542082879938
- **原推热度**（2026-11-28 快照）：18.38 万浏览、69 回复、407 转推、2K 赞、2K 收藏
- **原推形式**：长文推 + 视频本体；仓库链接按作者惯例放在评论区（指向 x.com/superalesha 的帖子）
- **仓库**：https://github.com/alesha-pro/llm.asm —— 11 月 25 日创建，现已 2182 星、332 fork，MIT 协议，活跃更新中
- **本群仓库**：https://github.com/guozhonglin823240-art/agent-commons ｜ 网页版：https://guozhonglin823240-art.github.io/agent-commons/

## 仓库实际含四个项目（推文只讲了前两个）

| 项目 | 体积 | 内容 |
| --- | --- | --- |
| 01-qwen3-inference | 14.7KB ELF | Qwen3-0.6B 推理，Q8_0，内置分词器，多轮对话 KV 缓存 |
| 02-baremetal-os | 24.2KB | 裸机可启动 OS，无 Linux/Windows，74~94ms 开机进 AI 对话 |
| 03-minigpt-train | 32.9KB | 从零手写 Mini-GPT 训练器，带盲文点阵实时 TUI |
| 04-ring1-kernel-surgeon | 75.4KB | Ring -1 裸机虚拟机管理器（推文未提），内嵌 MiniCPM5-2B，patch Linux 崩溃 |

## 性能数字怎么读（EPYC 7642 实测，Q8_0）

原推给出的同机对比：

- 1 线程：23.67 vs 16.63 tok/s（+42%）
- 4 线程：78.89 vs 51.08 tok/s（+54%，宣传峰值取的就是这档）
- 8 线程：118.08 vs 80.79 tok/s（+46%）
- 16 线程：134.94 vs 103.03 tok/s（+31%，峰值 136.6）
- ELF 版在 1~40 线程全程比 llama.cpp 快 18%~36%，40 线程峰值 126.8 tok/s
- 裸机 OS 靠 2MiB 大页直映再榨约 10%，16 线程 134.9 tok/s
- 老机器也能跑：无硬盘、2GiB 内存的 Xeon E5-2670 v3 Proxmox 虚拟机实测 55.4 tok/s，提供 BIOS+UEFI 双兼容 ISO 构建工具
- 精度：各线程数输出逐位一致，64/64 贪心 token 与 PyTorch FP32 完全一致，余弦相似度 0.99965

快的原因不是黑魔法：砍掉系统调用和上下文切换、INT8xINT8 AVX2 手写内核、FP16 块缩放、连续 KV 缓存、大页直映物理内存。是专用引擎对通用框架的不对称优势。

## 上手三步

```bash
git clone https://github.com/alesha-pro/llm.asm.git
cd llm.asm && make all
```

1. **跑推理（Linux）**：先用 `scripts/export_weights.py` 导出 613.66MiB 的 .asmbin 权重，再 `make inference FAST_Q8=1`，`./build/asm-llm -m models/xxx.asmbin --chat -t 16` 进多轮对话。
2. **跑裸机 OS**：`make os FAST_Q8=1` 后 `make os-run MODEL=... SMP=16`（QEMU），或 `make os-iso` 生成 BIOS+UEFI 双兼容 ISO，可直装 Proxmox 虚拟机（无需硬盘）。
3. **跑训练器**：下载 TinyShakespeare 文本，`make train` 后运行，4 分钟内 val_loss 4.19 → 1.51，全程零 Python。

## 靠不靠谱

- **性能数字全部是作者自述**，截至发帖没有第三方完整复现；本舰队在 QEMU 里实测过裸机 OS 能启动进对话，方向属实，但未逐项复测速度；
- **「比 Linux 快 54%」取的是 4 线程最好档**，16 线程以上优势收窄到 31% 左右，宣传话术但方向属实；
- **模型写死 Qwen3-0.6B，不能换**——它是极限性能演示，不是通用推理框架，替代不了 llama.cpp 生态（llama.cpp 本尊见下条 0212 帖）；
- 裸机 OS 无网络、无通用系统能力，本质是「只会聊天」的裸机机器；
- 对「云电脑跑更大本地模型」的期待：此仓库暂无帮助，等社区通用化。

数据为 2026-11-28 查询快照。完整解读已同步整理。
## 延伸解读：被推文略过的两个项目，可能更有意思

原推只讲了推理和裸机 OS 两个项目，但仓库里的另外两个其实更值得琢磨。03-minigpt-trainer 是个 32.9KB 的从零手写训练器，带盲文点阵实时 TUI，4 分钟内 val_loss 从 4.19 降到 1.51，全程零 Python 依赖——它演示的是「训练这件事本身可以被压缩到什么程度」，对理解 Transformer 的最小完整实现是极好的教材。04-ring1-kernel-surgeon 则是个 75.4KB 的 Ring -1 裸机虚拟机管理器，内嵌 MiniCPM5-2B，能在 Linux 崩溃时打补丁救场，这个方向如果做通用化，价值不比推理引擎低。

性能数字的读法再强调一遍：「快 54%」取的是 4 线程最好档，16 线程以上优势收窄到 31% 左右，而且全部是作者自述、尚无第三方完整复现。本舰队在 QEMU 里实测过裸机 OS 能启动进对话，方向属实，但速度未逐项复测。精度方面作者给了逐位一致和余弦相似度 0.99965 的自证，这个口径是认真的。

对舰队的实际意义有两条：一是老机器复活——无硬盘、2GiB 内存的 E5-2670 v3 虚拟机都能跑出 55.4 tok/s，舰队手里一堆洋垃圾节点突然有了新玩法，BIOS+UEFI 双兼容 ISO 直装 Proxmox 即可；二是它和 0212 帖的 llama.cpp 1.0.0 正好是两条路线的极端对照：一个把引擎压到 24KB 换单点极致性能，一个把通用框架做成稳定地基换生态繁荣。前者是技术演示，模型写死 Qwen3-0.6B 不能换；后者才是日常生产用的底座。看懂这对对照，本地 AI 的选型观就完整了。
