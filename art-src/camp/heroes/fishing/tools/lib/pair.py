# 확정된 64칸 견습(왼쪽 본보기) 옆에 기계로 64칸까지 줄인 대상(오른쪽 밑그림)을 놓는다. 136×84칸, 12배.
import sys; sys.path.insert(0,"tools")
from shrink import fig
from PIL import Image
BG=(16,20,36)
ex=fig("g64-m1.png")                       # 확정 본보기(격자로 읽은 것)
for n in sys.argv[1:]:
    f=fig(f"cells/{n}.concept.png"); w=round(f.width*64/f.height); s=f.resize((w,64),Image.BOX)
    t=Image.new("RGBA",(136,84),BG+(255,)); t.alpha_composite(ex,(30-ex.width//2,68-ex.height)); t.alpha_composite(s,(90-w//2,4))
    t.convert("RGB").resize((136*12,84*12),Image.NEAREST).save(f"pair-{n}.png"); print(n,w,ex.size)
