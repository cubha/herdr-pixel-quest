# 지금 후보(색 16가지 판)를 한 줄씩 떼어 12배 격자 참조 그림으로 만든다. 여섯째 칸에는 게임의 실제 펫을 본보기로 둔다.
import sys
from PIL import Image
A="/mnt/d/workspace/herdr-pixel-quest/mods/pixel-quest/art/"; BG=(16,20,36)
src=Image.open("/mnt/d/kbridge/camp-work-20261129/heroes-snap16-1x.png").convert("RGB")
slots=[(0,0),(44,0),(88,0),(0,54),(44,54)]
for r,n in enumerate("MF"):
    g=Image.new("RGBA",(132,108),BG+(255,))
    for i,(x,y) in enumerate(slots): g.paste(src.crop((i*44,r*54,i*44+44,r*54+54)),(x,y))
    cat=Image.open(A+"pet-cat-3-s.png").convert("RGBA"); sl=Image.open(A+"pet-slime-1-a.png").convert("RGBA")
    g.alpha_composite(cat,(94,56)); g.alpha_composite(sl,(98,86))
    g.convert("RGB").resize((132*12,108*12),Image.NEAREST).save(f"ref-{n}.png")
