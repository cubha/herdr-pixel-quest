# 확정 선 자세를 왼쪽·오른쪽에 똑같이 둔 격자(136x84칸, 12배): 오른쪽만 고치게 한다.
import sys
from PIL import Image
BG=(16,20,36); n=sys.argv[1]
ex=Image.open(f"/mnt/d/workspace/herdr-pixel-quest/art-src/camp/heroes/{n}.png").convert("RGBA")
t=Image.new("RGBA",(136,84),BG+(255,)); t.alpha_composite(ex,(26-ex.width//2,70-ex.height)); t.alpha_composite(ex,(82-ex.width//2,70-ex.height))
t.convert("RGB").resize((136*12,84*12),Image.NEAREST).save(f"in-edit-{n}.png")
