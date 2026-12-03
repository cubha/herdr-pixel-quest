#!/usr/bin/env bash
# 한 명씩: 낚시 자세 -> 격자 읽기 -> 낚싯대 지우기 -> 격자 읽기. 이미 있는 결과는 건너뛴다.
cd /mnt/d/kbridge/camp-work-20261202
G=~/.claude/skills/dot-concept/scripts/gemini-web.sh
for n in "$@"; do
  [ -f in-$n.png ] || python3 mk.py $n
  if [ ! -f out/fish-$n.png ]; then $G in-$n.png ${FP:-p/fishG.txt} out/fish-$n.png --wait 110 || $G in-$n.png ${FP:-p/fishG.txt} out/fish-$n.png --wait 110 || { echo "FAIL fish $n"; continue; }; fi
  python3 rd.py $n fish || { echo "FAIL read fish $n"; continue; }
  python3 mk2.py $n
  if [ ! -f out/sit-$n.png ]; then $G in-sit-$n.png p/sitG.txt out/sit-$n.png --wait 110 || $G in-sit-$n.png p/sitG.txt out/sit-$n.png --wait 110 || { echo "FAIL sit $n"; continue; }; fi
  python3 rd.py $n sit && echo "OK $n"
done
echo CHAIN-DONE
