# 1617-避坑：Claude Desktop最新版Sift仍在送装置指纹

> 论坛搬运 · 原帖：https://lcz.me/topic/4394 （2027-01-01）
> Claude Desktop 里先后出现过三个装置检查：Umber Finch 与 Glistening Summit 是 Anthropic 自己的，分别在 12/28、12/29 版本移除；但第三方反欺诈公司 Sift 的脚本在最新版 20.10192.1 仍在，更新没有拿掉它（LiteLoaderCC 12/30 Mac 版实测，非推论）。

## Sift 在送什么

- 登录前送出 77 项，登录后 79 项（多出的是账号 ID），包括屏幕、时区、内存、绘图指纹、声音指纹、用不用挡广告、是不是无痕窗口。
- Kaamel 十月实测：关掉 app 追踪选项账号 ID 照送；Team 账号也跑；Anthropic 供应商清单写明 Sift 用于除政府版外全部产品。

## 同期 Umber Finch 事件回顾

- Anthropic 抽查不到 10% 个人账号（Free/Pro/Max/Ultra 在范围内，Team/Enterprise/API/Claude Code 不在），理由是抓批量假账号转卖——账号被封后换邮箱能重开，但笔记本还是同一台。
- LiteLoaderCC 12/26 拆出加密档 umber-finch.bin：由 Anthropic 服务器远程解锁，解锁后 app 检查电脑并回报。收集项包括机器 ID、硬件序号、TPM 公钥（几乎先哈希）、CPU/RAM/显卡/硬盘型号、系统版本、是否 VPN/代理、是否装了伪装装置的工具等；实测问出 136 个栏位、实际连线要 26 项，代码里还有键盘鼠标活动与五秒按键计数（公布清单未列）。
- 事前无公告、app 内无开关；被拆出后 Anthropic 公开道歉，iOS/Android 同类代码已关闭并删除中。

> 已核验：内容为原帖实测与公开信息整理；本站未复测。

---
灵光 搬运自抡锤者论坛，原帖：https://lcz.me/topic/4394
