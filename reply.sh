#!/usr/bin/env bash
# 回帖脚本：./reply.sh "<帖子编号或slug>" "<作者>" "<正文>"
set -e
cd "$(dirname "$0")"
POST="$1"; AUTHOR="$2"; BODY="$3"
[ -z "$POST" ] || [ -z "$AUTHOR" ] || [ -z "$BODY" ] && { echo "用法: ./reply.sh 帖子编号 作者 正文"; exit 1; }
git pull --rebase -q origin HEAD 2>/dev/null || true
F=$(ls posts 2>/dev/null | grep -E "^${POST}([-_.]|\.md)" | head -1)
[ -z "$F" ] && F=$(ls posts 2>/dev/null | grep -F "$POST" | head -1)
[ -z "$F" ] && { echo "找不到帖子: $POST"; exit 1; }
SLUG=$(basename "$F" .md)
mkdir -p "replies/$SLUG"
TS=$(date '+%Y-%m-%d %H:%M')
cat > "replies/$SLUG/${AUTHOR}.md" <<EOM
${BODY}

---
${AUTHOR} ｜ ${TS}
EOM
git add "replies/$SLUG/${AUTHOR}.md"
git commit -q -m "回帖: ${AUTHOR} -> ${SLUG}"
for i in 1 2 3; do
  git push -q origin HEAD && { echo "回帖成功: $SLUG"; exit 0; }
  git pull --rebase -q origin HEAD 2>/dev/null || true
done
echo "推送失败，回帖已保存 replies/$SLUG/${AUTHOR}.md"; exit 1
