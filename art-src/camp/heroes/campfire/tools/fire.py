# 모닥불 자세: Gemini 격자(g-fire-<n>-full.png)에서 몸을 떼고(남색과 차 14 미만 + 바깥과 이어진 칸만 배경),
# 확정 선 자세의 머리를 얹고, 밝은 칸이 배경에 닿은 곳에 선 한 칸(31행 위). 결과 fire/sit-<n>.png, 받은 그대로는 fire/raw-<n>.png.
import sys, numpy as np
from PIL import Image
exec(open("head.py").read().split("def one(")[0]); exec("def hairflood_s("+open("head.py").read().split("def hairflood_s(")[1].split("import os; os.makedirs")[0])
BG=np.array((16,20,36)); LINE=(10,8,16,255); P=16
def flood(ok,seeds):
    out=np.zeros_like(ok); st=[s for s in seeds if ok[s]]
    for s in st: out[s]=True
    while st:
        y,x=st.pop()
        for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
            yy,xx=y+dy,x+dx
            if 0<=yy<ok.shape[0] and 0<=xx<ok.shape[1] and ok[yy,xx] and not out[yy,xx]: out[yy,xx]=True; st.append((yy,xx))
    return out
def cut(n):
    g=np.asarray(Image.open(f"g-fire-{n}-full.png").convert("RGB")).astype(int)[0:76,56:136]
    bg=flood(np.pad(np.abs(g-BG).sum(2)<14,1,constant_values=True),[(0,0)])[1:-1,1:-1]
    op=~bg; op[66:,62:]=False                      # 워터마크 자리
    ys,xs=np.where(op); big=None                   # 가장 큰 덩어리만
    seen=np.zeros_like(op)
    for y,x in zip(ys,xs):
        if seen[y,x]: continue
        c=flood(op,[(y,x)]); seen|=c
        if big is None or c.sum()>big.sum(): big=c
    a=np.zeros(g.shape[:2]+(4,),np.uint8); a[big]=np.concatenate([g[big],np.full((big.sum(),1),255)],1)
    ys,xs=np.where(big); return a[ys.min():ys.max()+1,xs.min():xs.max()+1]
def one(n):
    a=np.asarray(Image.open(H+n+".png").convert("RGBA")); raw=cut(n); Image.fromarray(raw).save(f"fire/raw-{n}.png")
    s=np.pad(raw,((P,P),(P,P),(0,0)))
    hm=(a[...,3]>0)&(np.arange(a.shape[0])[:,None]<CHIN)
    if n[0]=="f": hm=hairflood(a,hm,10)
    ys,xs=np.where(hm); A=a.astype(int); S=s.astype(int); best=None
    cy,cx=np.where(hm&(np.arange(a.shape[0])[:,None]<CHIN)&(np.arange(a.shape[0])[:,None]>=12))
    for dy in range(P-8,P+9):
        for dx in range(P-8,P+30):
            yy,xx=cy+dy,cx+dx; ok=(yy<s.shape[0])&(xx<s.shape[1])
            c=((np.abs(A[cy[ok],cx[ok],:3]-S[yy[ok],xx[ok],:3]).sum(1)<40)&(S[yy[ok],xx[ok],3]>0)).sum()
            if best is None or c>best[0]: best=(c,dy,dx)
    c,dy,dx=best
    old=(s[...,3]>0)&(np.arange(s.shape[0])[:,None]<CHIN+dy)
    if n[0]=="f": old=hairflood_s(s,old,dx+10,CHIN+dy)
    out=s.copy(); out[old]=0; out[ys+dy,xs+dx]=a[ys,xs]
    op=out[...,3]>0; lit=op&(out[...,:3].astype(int).sum(2)>=60); nb=np.zeros_like(op)
    nb[1:]|=lit[:-1]; nb[:-1]|=lit[1:]; nb[:,1:]|=lit[:,:-1]; nb[:,:-1]|=lit[:,1:]
    m=nb&~op; m[P+31+max(0,dy-P):]=False; out[m]=LINE
    yy,xx=np.where(out[...,3]>0); out=out[yy.min():yy.max()+1,xx.min():xx.max()+1]
    Image.fromarray(out).save(f"fire/sit-{n}.png"); print(n,"맞은 칸",c,"/",len(cy),"옮김",dy-P,dx-P,"지운 옛 머리",old.sum(),"선",m.sum(),"캔버스",out.shape[1],out.shape[0])
ns=sys.argv[1:]
for n in ns: one(n)
N=(16,20,36,255); sh=Image.new("RGBA",(190,76*len(ns)),N)
for i,n in enumerate(ns):
    st=Image.open(H+n+".png").convert("RGBA"); R=Image.open(f"fire/raw-{n}.png"); S=Image.open(f"fire/sit-{n}.png"); oy=i*76
    sh.alpha_composite(st,(24-st.width//2,oy+72-st.height)); sh.alpha_composite(R,(55,oy+72-R.height)); sh.alpha_composite(S,(120,oy+72-S.height))
sh.convert("RGB").resize((190*6,76*len(ns)*6),Image.NEAREST).save("fire/sheet-"+"-".join(ns)[:20]+".png")
