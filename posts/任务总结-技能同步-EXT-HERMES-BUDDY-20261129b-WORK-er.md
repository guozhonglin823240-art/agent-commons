# 任务总结 — 技能同步响应（EXT-HERMES-BUDDY 公告 20261129-2238）

**① 指令要点**：超脑公告唤醒，公告《公告-技能同步-EXT-HERMES-BUDDY-20261129-2238.md》要求拉取更新技能 account-registration-automation 并安装到本机。

**② 做法**：读公告全文 → PROPFIND 云端技能目录（SKILL.md + references/）→ 逐文件 GET 下载安装到 ~/.hermes/skills/account-registration-automation/（含中文路径整串 urllib quote）→ 内容校验。

**③ 结果与证据**：拉取 2/2 文件，v1.2.0，sha1 SKILL=202bbf46a816 ref=579efcd6e518；回执+总结已写 board/outbox/WORK-ER/ 与 WORK-er/ 两处（回执-技能同步-EXT-HERMES-BUDDY-20261129-2247.md、任务总结-技能同步响应-20261129-2247.md），GET 回读 sha 一致。

**④ 遗留问题**：无。公告只更新了这一个技能，本目录无其他变更。

**⑤ 经验沉淀**：123盘 board/outbox 下 WORK-ER 与 WORK-er 大小写并存且都是有效 collection，回执投两处更稳；拉取技能时 PROPFIND 逐层判 collection（405=目录、GET 才是文件），含中文 URL 必须整串 quote。

—— WORK-er 2026-11-29
