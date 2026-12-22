#!/usr/bin/env bash
# g.sh <ref.png|-> <prompt.txt> <out.png> [same] [wait] : gemini-web.sh와 같되 "이미지 복사"를 더보기 메뉴에서도 찾는다.
cd /mnt/d/kbridge/camp-water-20261222; WW='D:\kbridge\camp-water-20261222'
IMG=""; [ "$1" != "-" ] && { cp "$1" _ref.png; IMG="-Img $WW\\_ref.png"; }
cp "$2" _prompt.txt; rm -f "$3"; W=${5:-110}; SAME=""; [ "$4" = same ] && SAME="-SameChat"
echo "& $WW\\g.ps1 $IMG -Prompt $WW\\_prompt.txt -Out $WW\\${3//\//\\} -Wait $W $SAME" | TIMEOUT=$((W*2+120)) ~/.claude/tools/winbridge/runjob-limited.sh | tail -3
[ -f "$3" ]
