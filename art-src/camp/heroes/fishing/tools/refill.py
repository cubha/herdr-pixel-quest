# 추출 때 배경으로 잘못 읽힌 어두운 칸(바지·그늘)을 시안 격자의 원래 색으로 되살린다.
# 배경 = 남색과 거의 같은 색(차 14 미만)이면서 그림 바깥과 이어진 칸뿐. 머리(30행 위)는 건드리지 않는다.
import sys, numpy as np
from PIL import Image
BG=np.array((16,20,36))
def one(n, flip=False):
    f=np.asarray(Image.open(f"g-fish-{n}-full.png").convert("RGB")).astype(int); s=np.asarray(Image.open(f"g-sit-{n}-full.png").convert("RGB")).astype(int)
    d=np.abs(f-s).sum(2)>40; d[:,:56]=False; d[66:,118:]=False; piece=d&~(np.abs(f-BG).sum(2)<40)
    sb=np.abs(s-BG).sum(2)>=40; sb[:,:56]=False; sb[66:,118:]=False
    ys,xs=np.where(sb|piece); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    g=s[y0:y1,x0:x1]; 
    if flip: g=g[:,::-1]
    a=np.asarray(Image.open(f"pose2/sit-{n}.png").convert("RGBA")).copy(); assert a.shape[:2]==g.shape[:2],(a.shape,g.shape)
    strict=np.pad(np.abs(g-BG).sum(2)<14,1,constant_values=True); out=np.zeros_like(strict); st=[(0,0)]; out[0,0]=True
    while st:
        y,x=st.pop()
        for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
            yy,xx=y+dy,x+dx
            if 0<=yy<strict.shape[0] and 0<=xx<strict.shape[1] and strict[yy,xx] and not out[yy,xx]: out[yy,xx]=True; st.append((yy,xx))
    out=out[1:-1,1:-1]
    wm=np.zeros(a.shape[:2],bool); wm[max(0,66-y0):,max(0,118-x0):]=True   # 워터마크 자리
    if flip: wm=wm[:,::-1]
    a[wm]=0
    m=(a[...,3]==0)&~out&~wm; m[:30]=False
    a[m]=np.concatenate([g[m],np.full((m.sum(),1),255)],1).astype(np.uint8)
    Image.fromarray(a).save(f"pose2/sit-{n}.png"); print(n,"되살린 칸",m.sum())
if __name__=="__main__":
    for n in sys.argv[1:]: one(n)
