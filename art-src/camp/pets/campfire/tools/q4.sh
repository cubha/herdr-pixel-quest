#!/usr/bin/env bash
cd /mnt/d/kbridge/camp-scene-20261213
a=${A0:-0}
for k in "$@"; do
  for t in 1 2 3; do
    rm -f out3/$k.png; ./g4.sh $k $a; a=$(( (a+1)%3 ))
    [ -f out3/$k.png ] && [ "$(python3 -c "from PIL import Image;im=Image.open('out3/$k.png');print(int(im.width*100//im.height>=220 and im.width>=1500))")" = 1 ] && break
    [ -f out3/$k.png ] && mv out3/$k.png bad/$k-q3-$t.png
  done
  echo "RES $k $([ -f out3/$k.png ] && echo ok || echo fail)"
done
echo Q4-DONE
