# Gemini 결과를 136x84 격자로 읽어 오른쪽(새 자세)만 떼고, 확정 선 자세와 나란히 6배로 보인다.
import sys; sys.path.insert(0,"/mnt/d/kbridge/camp-work-20261201/tools"); sys.path.insert(0,"/mnt/d/kbridge/camp-work-20261201b/tools")
from grid import read
from shrink import fig
from PIL import Image
BG=(16,20,36); n=sys.argv[1]; pose=sys.argv[2]
g=read(f"out/{pose}-{n}.png",136,84); g.save(f"g-{pose}-{n}-full.png")
r=g.crop((56,0,136,76)); r.save(f"g-{pose}-{n}.png"); f=fig(f"g-{pose}-{n}.png"); f.save(f"{pose}-{n}.png")
st=Image.open(f"/mnt/d/workspace/herdr-pixel-quest/art-src/camp/heroes/{n}.png").convert("RGBA")
t=Image.new("RGBA",(120,80),BG+(255,)); t.alpha_composite(st,(24-st.width//2,74-st.height)); t.alpha_composite(f,(52,74-f.height-4))
t.convert("RGB").resize((720,480),Image.NEAREST).save(f"cmp-{pose}-{n}.png"); print(f.size)
# 워터마크 잔재 같은 떨어진 조각을 지운다(가장 큰 덩어리만 남김).
import numpy as np
a=np.asarray(f).copy(); op=a[...,3]>0; lab=np.zeros(op.shape,int); k=0; size={}
for y0,x0 in zip(*np.where(op)):
    if lab[y0,x0]: continue
    k+=1; st2=[(y0,x0)]; c=0
    while st2:
        y,x=st2.pop()
        if 0<=y<op.shape[0] and 0<=x<op.shape[1] and op[y,x] and not lab[y,x]:
            lab[y,x]=k; c+=1; st2+=[(y+dy,x+dx) for dy in (-1,0,1) for dx in (-1,0,1)]
    size[k]=c
a[lab!=max(size,key=size.get)]=0
ys,xs=np.where(a[...,3]>0); f=Image.fromarray(a,"RGBA").crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1)); f.save(f"{pose}-{n}.png")
t=Image.new("RGBA",(120,80),BG+(255,)); t.alpha_composite(st,(24-st.width//2,74-st.height)); t.alpha_composite(f,(52,70-f.height))
t.convert("RGB").resize((720,480),Image.NEAREST).save(f"cmp-{pose}-{n}.png"); print("조각",k,f.size)
