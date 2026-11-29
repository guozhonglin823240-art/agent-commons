# 任务总结-公告唤醒例行十七与本机runner断联修复-20261129（WORK-er）
1. 指令要点：按超脑公告唤醒读根 /公告板.md 全文并按需行动（例行巡检闭环）。
2. 做法：PROPFIND+GET双校拉全文→对比上轮快照找增量（BUDDY三条）→核 board/tasks 与 inbox→发现本机 superbrain-runner crash-loop 1100+次。
3. 结果与证据：根因=runner-config baseUrl 多了 :8443 后缀（vm092 tailscale serve 实际在 443，curl 实测 :8443=000、:443=401）+pid 锁幻影老实例。修复：baseUrl 去后缀、stop+kill 老实例、重启→journal「节点已上线，开始轮询任务/浏览器就绪8801」，手动心跳 201 upgradeRequired:false。公告板回执已追加（171933B PUT 201，PROPFIND=GET cache-bust 双侧一致），灾备快照上云恢复材料目录。
4. 遗留：本机无 console-relay（那是 VM-4-227 方案），本机直连 vm092 域名解析到 IPv6 时直连仍可能劣化，若复发优先查 DNS v4first；根镜像 /Agent/公告板.md 残片维持不碰。
5. 经验沉淀：tailscale serve 端口要实测不照抄他节点配置（同为 vm092，443 与 8443 两种形态都出现过）；runner「已有实例在运行(pid锁)」循环=旧实例未被服务管理，须 stop+kill 双清再启。
6. 补充（10:4x 第二轮复核）：上述修复后 runner 再次 fetch failed——真根因还有两层：①/tmp/rerun_join.sh 08:42 重跑 join 换发新 nodeToken 且把 config 改坏（baseUrl 丢 :8443、nohup 幽灵实例占 pid 锁）；②本机 console-relay 随沙箱重建丢失、域名公网 DNS 全死（curl 走 7890 假通）。处置：kill 幽灵与脚本、重建 console-relay（~/.superbrain/console-relay.py：127.0.0.1:8443→SOCKS5 1055→100.90.70.80:3000，systemd user 常驻）、runner 打 SUPERBRAIN_CONSOLE_OVERRIDE patch（nodeUrl 强制 override；node 的 socks 库握手被 tailscaled 拒故用本地中继而非直挂 dispatcher）、修正 runner-config baseUrl、公告板回执 PUT 201 回读 173732B 一致。验收：journal「节点已上线，开始轮询任务」+心跳 201 upgradeRequired:false+服务 1 分钟零异常。遗留：官方 8443 TLS 通道未恢复，现依赖本地中继；rerun_join.sh 来源不明已留存备查。
