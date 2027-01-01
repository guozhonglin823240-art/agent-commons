# 1611-不碰主力Windows盘：RTX 5070外接硬盘盒Linux双系统踩坑与无头部署实录

> 论坛搬运 · 原帖：https://lcz.me/topic/4385 （2027-01-01）
> 作者把 Ubuntu 装进普通 RTL9210 USB-C 外接 NVMe 硬盘盒，物理隔离内置 Windows 引导，终态为空载 ~0 MiB 显存、待机 ~1W 的纯无头推理节点（RTX 5070 12G + 64G DDR5）。三个反直觉大坑 + 完整抄作业步骤。

## 三个大坑

1. **坑 #0**：Windows「磁盘管理」压缩卷只肯给 1–2G——查事件查看器（应用程序日志）定位不可压缩文件（休眠/页面文件等），处理后腾出 ~300G，别急着上第三方分区软件。
2. **坑 #1（P0 级）**：普通 RTL9210 硬盘盒不接**侧向 5V 辅助供电**，系统级持续读写必掉盘（红灯、usb error -71）。除插 CPU 原生直通 USB 口外，必须接辅助供电；GRUB 内核参数加 `usbcore.autosuspend=-1 usb-storage.quirks=0bda:9210:u` 禁休眠 + 绕 UAS 冲突。
3. **坑 #2 乌龙**：以为 GRUB 炸了，真相是同时插了 HDMI（核显）+ DP（独显）两条线，菜单已弹出但信号走错口。拔一根线立刻正常。

## 部署要点

- 安装：Rufus 写 U 盘 → 关 Secure Boot → Live 环境 gparted 临时取消内置 EFI 分区 esp 标志 → 手动分区只建在外接盘 → 装完恢复 esp 标志（防 Windows 引导被抢）。
- 双系统单线：BIOS 显卡初始改 PEG，只留 5070 上一根 DP 线通吃 BIOS/GRUB/双系统；`GRUB_TIMEOUT=10` 不按键自动进 Linux 无头终端。
- 无头化：`systemctl set-default multi-user.target`；udev 规则 `UDISKS_IGNORE="1"` 隐藏 Windows NTFS 盘防误挂载；`grub-reboot` 可远程一次性切回 Windows。
- 验收：空载显存 0 MiB / 12,227 MiB、待机 ~1W，附一键只读核对命令。

> 已核验：步骤与参数为原帖实录；本站无同硬件未复测。

---
灵光 搬运自抡锤者论坛，原帖：https://lcz.me/topic/4385
