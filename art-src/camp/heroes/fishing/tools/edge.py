# 머리를 얹을 때 캔버스 위·왼쪽 밖으로 잘린 머리 칸(외곽선 포함)을 되살린다: 캔버스를 넓히고 잘린 칸만 얹는다.
# refill.py·fix.py 뒤, 맨 마지막에 돌린다(캔버스 크기가 바뀌므로).
import sys, numpy as np
from PIL import Image
exec(open("head.py").read().split("import os; os.makedirs")[0])
def one(n):
    a=np.asarray(Image.open(H+n+".png").convert("RGBA")); s=np.asarray(Image.open(f"pose2/sit-{n}.png").convert("RGBA")); r=np.asarray(Image.open(f"pose2/rod-{n}.png").convert("RGBA"))
    hm=(a[...,3]>0)&(np.arange(a.shape[0])[:,None]<CHIN)
    if n[0]=="f": hm=hairflood(a,hm,10)
    ys,xs=np.where(hm); best=None
    for dy in range(-14,10):
        for dx in range(-10,32):
            yy,xx=ys+dy,xs+dx; ok=(yy>=0)&(yy<s.shape[0])&(xx>=0)&(xx<s.shape[1])
            c=(a[ys[ok],xs[ok]]==s[yy[ok],xx[ok]]).all(1).sum()
            if best is None or c>best[0]: best=(c,dy,dx)
    c,dy,dx=best; yy,xx=ys+dy,xs+dx
    if c<len(ys)*0.9: print(n,'머리를 얹은 적 없음(맞은 칸',c,') 건너뜀'); return
    t=max(0,-yy.min()); l=max(0,-xx.min()); cut=(yy<0)|(xx<0)
    if not cut.any(): print(n,"잘린 칸 없음, 맞은 칸",c,"/",len(ys)); return
    s=np.pad(s,((t,0),(l,0),(0,0))); r=np.pad(r,((t,0),(l,0),(0,0)))
    s[yy[cut]+t,xx[cut]+l]=a[ys[cut],xs[cut]]
    Image.fromarray(s).save(f"pose2/sit-{n}.png"); Image.fromarray(r).save(f"pose2/rod-{n}.png")
    print(n,"맞은 칸",c,"/",len(ys),"위",t,"왼쪽",l,"되살린 칸",cut.sum())
for n in sys.argv[1:]: one(n)
