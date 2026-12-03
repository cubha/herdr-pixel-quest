# 확정 선 자세의 머리를 그대로 떼어, 이미 받은 앉은 자세의 (뒤틀린) 머리 자리에 얹는다. 새 그림은 그리지 않는다.
import sys, numpy as np
from PIL import Image
H="/mnt/d/workspace/herdr-pixel-quest/art-src/camp/heroes/"
CHIN=29
def hairflood(a, seed, xmax):
    # 턱 아래로 내려온 뒷머리(포니테일): 머리 색과 가까운 칸을 seed에서 이어 붙인다.
    top=a[2:10][a[2:10,:,3]>0][:,:3].astype(int)
    pal=np.unique(top//24,axis=0)*24+12
    near=(np.abs(a[...,:3].astype(int)[:,:,None,:]-pal[None,None]).sum(3).min(2)<50)|((a[...,:3].sum(2)<90)&(a[...,3]>0))
    near&=a[...,3]>0; near[:,xmax:]=False
    m=seed.copy(); st=list(zip(*np.where(seed)))
    while st:
        y,x=st.pop()
        for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
            yy,xx=y+dy,x+dx
            if 0<=yy<a.shape[0] and 0<=xx<a.shape[1] and near[yy,xx] and not m[yy,xx] and yy<CHIN+12: m[yy,xx]=True; st.append((yy,xx))
    return m
def one(n, flip=False):
    a=np.asarray(Image.open(H+n+".png").convert("RGBA")); s=np.asarray(Image.open(f"pose/sit-{n}.png").convert("RGBA")).copy()
    r=np.asarray(Image.open(f"pose/rod-{n}.png").convert("RGBA")).copy()
    hm=(a[...,3]>0)&(np.arange(a.shape[0])[:,None]<CHIN)
    if n[0]=="f": hm=hairflood(a,hm,10)
    ys,xs=np.where(hm); A=a.astype(int); S=s.astype(int); best=None
    core=hm&(np.arange(a.shape[0])[:,None]<CHIN)&(np.arange(a.shape[0])[:,None]>=12)   # 얼굴 높이로 맞춘다
    cy,cx=np.where(core)
    for dy in range(-8,9):
        for dx in range(-8,30):
            yy,xx=cy+dy,cx+dx; ok=(yy>=0)&(yy<s.shape[0])&(xx>=0)&(xx<s.shape[1])
            c=((np.abs(A[cy[ok],cx[ok],:3]-S[yy[ok],xx[ok],:3]).sum(1)<40)&(S[yy[ok],xx[ok],3]>0)).sum()
            if best is None or c>best[0]: best=(c,dy,dx)
    c,dy,dx=best
    old=(s[...,3]>0)&(np.arange(s.shape[0])[:,None]<CHIN+dy)
    if n[0]=="f":
        sh=np.zeros_like(old); t=np.roll(np.roll(np.pad(a,((0,s.shape[0]-a.shape[0] if s.shape[0]>a.shape[0] else 0),(0,s.shape[1]-a.shape[1]),(0,0)))[:s.shape[0]],dy,0),dx,1)
        global CH; old=hairflood_s(s,old,dx+10,CHIN+dy)
    out=s.copy(); out[old]=0
    yy,xx=ys+dy,xs+dx; ok=(yy>=0)&(yy<s.shape[0])&(xx>=0)&(xx<s.shape[1])
    out[yy[ok],xx[ok]]=a[ys[ok],xs[ok]]
    Image.fromarray(out).save(f"pose2/sit-{n}.png"); Image.fromarray(r).save(f"pose2/rod-{n}.png")
    print(n,"맞은 칸",c,"/",core.sum(),"옮김",dy,dx,"지운 옛 머리",old.sum(),"얹은",ok.sum())
def hairflood_s(s,seed,xmax,chin):
    top=s[2:10][s[2:10,:,3]>0][:,:3].astype(int); pal=np.unique(top//24,axis=0)*24+12
    near=(np.abs(s[...,:3].astype(int)[:,:,None,:]-pal[None,None]).sum(3).min(2)<50)|((s[...,:3].sum(2)<90)&(s[...,3]>0))
    near&=s[...,3]>0; near[:,xmax:]=False
    m=seed.copy(); st=list(zip(*np.where(seed)))
    while st:
        y,x=st.pop()
        for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
            yy,xx=y+dy,x+dx
            if 0<=yy<s.shape[0] and 0<=xx<s.shape[1] and near[yy,xx] and not m[yy,xx] and yy<chin+12: m[yy,xx]=True; st.append((yy,xx))
    return m
import os; os.makedirs("pose2",exist_ok=True)
ns=sys.argv[1:]
for n in ns: one(n)
BG=(16,20,36,255); sh=Image.new("RGBA",(250,76*len(ns)),BG)
for i,n in enumerate(ns):
    st=Image.open(H+n+".png").convert("RGBA"); O=Image.open(f"pose/sit-{n}.png"); S=Image.open(f"pose2/sit-{n}.png"); R=Image.open(f"pose2/rod-{n}.png")
    oy=i*76; sh.alpha_composite(st,(22-st.width//2,oy+72-st.height)); sh.alpha_composite(O,(45,oy+70-O.height)); sh.alpha_composite(S,(115,oy+70-S.height)); sh.alpha_composite(S,(180,oy+70-S.height)); sh.alpha_composite(R,(180,oy+70-S.height))
sh.convert("RGB").resize((250*5,76*len(ns)*5),Image.NEAREST).save("pose2/sheet-"+ns[0][0]+".png")
