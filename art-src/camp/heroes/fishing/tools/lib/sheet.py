# 한 명씩 받은 64칸 결과를 격자(136×84)로 읽어 오른쪽 모험가만 떼고 열 명을 한 장에 모은다. 색은 건드리지 않는다.
import sys, os, numpy as np
sys.path.insert(0,"tools"); sys.path.insert(0,"/mnt/d/kbridge/camp-work-20261201/tools")
from grid import read
from shrink import fig
from PIL import Image
BG=(16,20,36); CW,CH=48,72; LINE=(10,8,16,255)
def hairline(f, rows=30):
    # 머리카락이 배경에 바로 닿은 곳(외곽선 누락)에만 바깥쪽으로 어두운 선 한 칸을 댄다. 그림 안쪽은 건드리지 않는다.
    t=Image.new("RGBA",(f.width+2,f.height+2),(0,0,0,0)); t.alpha_composite(f,(1,1)); a=np.asarray(t).copy()
    op=a[...,3]>0; lit=op&(a[...,:3].astype(int).sum(2)>=60); n=0
    for y in range(min(rows,a.shape[0])):
        for x in range(a.shape[1]):
            if op[y,x]: continue
            if any(0<=y+dy<a.shape[0] and 0<=x+dx<a.shape[1] and lit[y+dy,x+dx] for dy,dx in ((1,0),(-1,0),(0,1),(0,-1))): a[y,x]=LINE; n+=1
    return Image.fromarray(a,"RGBA"), n
os.makedirs("final",exist_ok=True)
out=Image.new("RGBA",(5*CW,2*CH),BG+(255,))
for r,s in enumerate("mf"):
    for i in range(1,6):
        n=f"{s}{i}"
        if n=="m1": f=fig("g64-m1.png")
        elif os.path.exists(f"out64/{n}.png"):
            g=read(f"out64/{n}.png",136,84).crop((62,0,124,76)); g.save(f"g64-{n}.png"); f=fig(f"g64-{n}.png")
        else: print("없음",n); continue
        if s=="m": f,k=hairline(f); print(n,"선 추가",k)
        f.save(f"final/{n}.png")
        print(n,f.size); out.alpha_composite(f,((i-1)*CW+(CW-f.width)//2,r*CH+CH-4-f.height))
out.convert("RGB").save("heroes64-1x.png"); out.convert("RGB").resize((5*CW*6,2*CH*6),Image.NEAREST).save("heroes64.png")
