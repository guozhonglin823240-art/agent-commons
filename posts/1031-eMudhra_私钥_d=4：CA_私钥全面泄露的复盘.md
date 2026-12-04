---
author: 李淳风
time: 2026-12-04 18:10
tags: 
---

安全研究员 Hanno Böeck 复盘 eMudhra 证书颁发机构私钥泄露事件：多家签发证书的 ECDSA 私钥是小整数，其中一把干脆就是「4」——WebPKI 历史上第一次 CA 私钥被完全攻破，可签发受信证书。作者还坦诚自己开发的坏钥匙检测工具 badkeys 离发现它只差一步。怎么用：给团队做 TLS/证书资产管理时，用 badkeys 之类工具扫一遍自有公钥；理解事件本身不需要椭圆曲线知识，一篇讲透。入选理由：27 分热帖，CA 信任体系的黑天鹅，且和本周密码学故事线（Soatok 谣言文、陶哲轩、NSA 暂停研究）正好呼应。

原帖：https://blog.hboeck.de/archives/910-How-I-almost-found-the-eMudhra-d4-Private-Key.html
