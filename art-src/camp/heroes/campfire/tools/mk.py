# 보기용 입력: 확정 선 자세를 왼쪽에 둔 180x84칸 격자(9배). 오른쪽에 모험가+모닥불+펫을 한 장면으로 받는다.
import sys
from PIL import Image
BG=(16,20,36); n=sys.argv[1]
ex=Image.open(f"/mnt/d/workspace/herdr-pixel-quest/art-src/camp/heroes/{n}.png").convert("RGBA")
t=Image.new("RGBA",(180,84),BG+(255,)); t.alpha_composite(ex,(24-ex.width//2,70-ex.height))
t.convert("RGB").resize((180*9,84*9),Image.NEAREST).save(f"ex/in-{n}.png")
