#!/usr/bin/env bash
# 한쪽 무릎 세워 앉기: 한 명씩 장면(모험가+모닥불+펫)으로 받는다. 이미 있는 결과는 건너뛴다. 두 번 연달아 실패하면 한도로 보고 멈춘다.
cd /mnt/d/kbridge/camp-work-20261202
G=~/.claude/skills/dot-concept/scripts/gemini-web.sh
for n in "$@"; do
  p=ex/p-D.txt; case $n in m5|f5) p=ex/p-D-cape.txt;; esac
  [ -f ex/outD-$n.png ] && continue
  $G ex/in-$n.png $p ex/outD-$n.png --wait 110 || $G ex/in-$n.png $p ex/outD-$n.png --wait 110 || { echo "FAIL $n"; break; }
  echo "OK $n"
done; echo D-DONE
