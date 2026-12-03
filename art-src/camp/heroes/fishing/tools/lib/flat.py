# Gemini에 줄 밑그림: 한 명씩 색을 7가지로 묶고 3×3 다수결로 잔점을 없앤다(완성본이 아니라 입력용).
import numpy as np
from PIL import Image
A="/mnt/d/workspace/herdr-pixel-quest/mods/pixel-quest/art/"; BG=(16,20,36)
src=Image.open("/mnt/d/kbridge/camp-work-20261129/heroes-snap16-1x.png").convert("RGB")
slots=[(0,0),(44,0),(88,0),(0,54),(44,54)]
def flat(c):
    a=np.asarray(c).astype(int); bg=np.abs(a-BG).sum(2)<12; blk=(a.sum(2)<60)&~bg
    body=~bg&~blk; px=a[body].astype("uint8").reshape(1,-1,3)
    p=Image.fromarray(px).quantize(6,method=Image.Quantize.MAXCOVERAGE,kmeans=6,dither=Image.Dither.NONE)
    pal=np.array(p.getpalette()[:18]).reshape(6,3)
    idx=np.full(a.shape[:2],7); idx[body]=np.asarray(p).ravel(); idx[blk]=6
    out=idx.copy(); H,Wd=idx.shape
    for _ in range(2):
        cur=out.copy()
        for y in range(1,H-1):
            for x in range(1,Wd-1):
                if cur[y,x]>=6: continue
                n=cur[y-1:y+2,x-1:x+2].ravel(); m=n[n<6]
                v,cn=np.unique(m,return_counts=True)
                if (n==cur[y,x]).sum()<=2: out[y,x]=v[cn.argmax()]
    pal=np.vstack([pal,(8,5,12),BG]); return Image.fromarray(pal[out].astype("uint8"))
for r,n in enumerate("MF"):
    g=Image.new("RGBA",(132,108),BG+(255,))
    for i,(x,y) in enumerate(slots): g.paste(flat(src.crop((i*44,r*54,i*44+44,r*54+54))),(x,y))
    cat=Image.open(A+"pet-cat-3-s.png").convert("RGBA"); sl=Image.open(A+"pet-slime-1-a.png").convert("RGBA")
    g.alpha_composite(cat,(94,56)); g.alpha_composite(sl,(98,86))
    g.convert("RGB").resize((132*12,108*12),Image.NEAREST).save(f"ref2-{n}.png")
