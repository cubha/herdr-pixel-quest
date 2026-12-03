# 확정 견습(왼쪽 본보기)만 놓고 오른쪽을 비운 격자. 136x84칸, 12배.
import sys; sys.path.insert(0,"/mnt/d/kbridge/camp-work-20261201b/tools")
from PIL import Image
BG=(16,20,36); n=sys.argv[1]
ex=Image.open(f"/mnt/d/workspace/herdr-pixel-quest/art-src/camp/heroes/{n}.png").convert("RGBA")
t=Image.new("RGBA",(136,84),BG+(255,)); t.alpha_composite(ex,(26-ex.width//2,70-ex.height))
t.convert("RGB").resize((136*12,84*12),Image.NEAREST).save(f"in-{n}.png"); print(ex.size)
