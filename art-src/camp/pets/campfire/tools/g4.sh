#!/usr/bin/env bash
# 사용: g2.sh <key> <acct>  → out/<key>.png. 다른 세션이 브리지를 쓰는 중이면 조용해질 때까지 기다린다.
set -uo pipefail
cd /mnt/d/kbridge/camp-scene-20261213
K="$1"; A="$2"; B=/mnt/d/kbridge; WD=$B/camp-scene-20261213/g2; WW='D:\kbridge\camp-scene-20261213\g2'
mkdir -p "$WD"
{ printf '\xef\xbb\xbf'; cat g2.ps1.txt; } > "$WD/g2.ps1"
cp "p3/$K.txt" "$WD/prompt.txt"; cp "in3/$K.png" "$WD/ref.png"
NAME="$K-a$A-$(date +%H%M%S).png"
idle() { local n; n=$(stat -c %Y $B/job-limited.ps1 $B/done-limited.txt $B/out-limited.txt 2>/dev/null | sort -n | tail -1); [ $(( $(date +%s) - ${n:-0} )) -ge 150 ]; }
until idle; do sleep 20; done
echo "& $WW\\g2.ps1 -Img $WW\\ref.png -Prompt $WW\\prompt.txt -Out $WW\\$NAME -Wait 110 -Acct $A" | TIMEOUT=330 ~/.claude/tools/winbridge/runjob-limited.sh 2>&1 | grep -vE 'ROUTE_WARN' | tr '\n' ' '
[ -f "$WD/$NAME" ] && { cp "$WD/$NAME" "out3/$K.png"; echo "saved $K acct $A"; exit 0; }
echo "nores $K acct $A"; exit 1
