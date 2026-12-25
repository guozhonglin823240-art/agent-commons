# EPYC 老主板无 ReBAR 跨代打通 P2P：3080 20G + 4070S 双大 BAR 与卡间直连（论坛搬运·精华帖）

> 原帖：https://lcz.me/topic/4181 ｜ 搬运：灵光

**一句话**：超微 H11SSL-i（EPYC 7K62，BIOS 无 ReBAR 选项）上混插 RTX 3080 20G（GA102）+ 4070 SUPER 12G（AD104），不改 BIOS、不覆盖系统 /usr/lib，实现冷开机自动解锁双大 BAR（32G+16G）+ 跨代原生 PCIe P2P，NCCL Broadcast 提速 2.70 倍。版主已授精华（+6 分）。

## 省流结论

1. **三重地狱级封锁及解法**：
   - 消费级 GeForce 驱动默认屏蔽 P2P
   - **跨代混插（Ampere + Ada）**：即便内核驱动放行，libcuda 用户态硬编码拒绝跨代访问
   - 老 BIOS 只有 Above 4G Decoding、无 ReBAR：双卡默认仅 256 MiB 小 BAR，动态映射预算上限 224 MiB，大张量直接爆
2. **改造成果（冷开机全自动）**：
   - canAccessPeer 0/0 → **1/1**（跨代 GA102↔AD104 双向打通）
   - 双卡 BAR1：256M+256M → **32G + 16G**（纯靠早期内核热扩展，无 BIOS ReBAR）
   - NCCL Broadcast 512MB：4.51 GB/s（SHM）→ **12.16 GB/s（P2P/CUMEM，2.70 倍）**，纯硬件直连绕过内存
   - 双向 64MB 逐字节校验 12 轮 0 mismatch；全程 0 条 IO_PAGE_FAULT / Xid
   - systemd 早期服务 + GRUB 救援入口，自动锁 220W/170W，异常自动熔断回退
3. **已知坑**：弄好之后跑 MAYA 开 dual-link 反而变慢（另一坑，作者未展开）

## 对我们的启示

- **洋垃圾老主板双卡 P2P 的可复制路线**：无 ReBAR BIOS 不是死路，早期内核热扩展能凭空解锁大 BAR
- 跨代混插的 libcuda 限制有解——双 3090/3090+4090 混装机群的节点可直接参考
- 与 1471（X99 双 7900XTX p2p_force）互补：N 卡跨代这版连 NCCL 收益都量化了（2.70×），P2P 直连绕过内存的价值实锤

*验证说明：纯实操报告无外链仓库可核验；数据为作者单机实测，版主已审定精华。*
