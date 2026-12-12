# 야영지 컷샷: 모험가 + 모닥불 + 열두 펫, 단계별 한 장면씩. 그림은 전부 확정본 조각(코드로 그린 것 없음).
from PIL import Image
import numpy as np
K=4; BG=(16,20,36,255); W="/mnt/d/kbridge/camp-work-20261202/knee/"
sc=Image.open(W+"scene-m1.png").convert("RGBA"); a=np.array(sc)[:,:,3]>0
cols=np.where(a.any(0))[0]; runs=[]; s=cols[0]; p=s
for c in cols[1:]:
    if c-p>2: runs.append((s,p)); s=c
    p=c
runs.append((s,p)); f0,f1=runs[1]; fire=sc.crop((f0,0,f1+1,sc.height)); fire=fire.crop(fire.getbbox())
ORD=[["slime","cat","owl","rooster","mushroom","ghost"],["goldslime","crownkit","ember","mimic","bat","dragon"]]
HERO=["m1","f3","m5"]; rows=[]
for st in (1,2,3):
    h=Image.open(W+f"sit-{HERO[st-1]}.png").convert("RGBA"); h=h.crop(h.getbbox())
    ps=[[Image.open(f"set9/{k}-{st}.png").convert("RGBA") for k in r] for r in ORD]
    ps=[[p.crop(p.getbbox()) for p in r] for r in ps]
    hb=max(p.height for p in ps[0]); hf=max(p.height for p in ps[1])
    H=max(h.height, hb+hf+4)+8; cw=48
    Wd=6+h.width+6+fire.width+10+6*cw+cw//2+6
    t=Image.new("RGBA",(Wd,H),BG); base=H-4
    t.alpha_composite(h,(6,base-h.height)); fx=6+h.width+6; t.alpha_composite(fire,(fx,base-fire.height))
    x0=fx+fire.width+10
    for i,p in enumerate(ps[0]): t.alpha_composite(p,(x0+cw//2+i*cw+(cw-p.width)//2, base-hf-4-p.height))
    for i,p in enumerate(ps[1]): t.alpha_composite(p,(x0+i*cw+(cw-p.width)//2, base-p.height))
    rows.append(t)
Wm=max(r.width for r in rows); Hs=sum(r.height for r in rows)+6*(len(rows)-1)
o=Image.new("RGBA",(Wm,Hs),BG); y=0
for r in rows:
    o.paste(r,(0,y)); y+=r.height
    if y<Hs: o.paste((40,46,70,255),(0,y,Wm,y+6)); y+=6
o.save("camp-cut11-1x.png"); o.resize((Wm*K,Hs*K),Image.NEAREST).save("camp-cut11.png"); print(o.size, fire.size)
