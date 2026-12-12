import os
# 야영지 펫 읽기: 220x88 격자 -> 아랫줄(44행 아래)·X0열 오른쪽에서 덩어리 셋을 왼쪽부터 pet/<k>-1..3.png
# 경계선(모험가 규칙): 바깥 어두운 선은 안쪽 칸에 닿은 한 칸만 남기고, 밝은 칸이 배경에 바로 닿은 곳엔 선 한 칸을 댄다.
import sys, numpy as np
sys.path.insert(0,"/mnt/d/kbridge/camp-work-20261201/tools")
from grid import read
from PIL import Image
C,R=220,88; BG=np.array((16,20,36)); LINE=(10,8,16,255)
def flood(ok,seeds):
    out=np.zeros_like(ok); st=[s for s in seeds if ok[s]]
    for s in st: out[s]=True
    while st:
        y,x=st.pop()
        for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
            yy,xx=y+dy,x+dx
            if 0<=yy<ok.shape[0] and 0<=xx<ok.shape[1] and ok[yy,xx] and not out[yy,xx]: out[yy,xx]=True; st.append((yy,xx))
    return out
def near(m,d8=True):
    n=np.zeros_like(m); p=np.pad(m,1)
    for dy in (-1,0,1):
        for dx in (-1,0,1):
            if (dy or dx) and (d8 or not (dy and dx)): n|=p[1+dy:1+dy+m.shape[0],1+dx:1+dx+m.shape[1]]
    return n
def outline(s):
    a=np.pad(s,((2,2),(2,2),(0,0))); op=a[...,3]>0; v=a[...,:3].astype(int)
    dark=op&((v.sum(2)<60)|((np.abs(v-BG).sum(2)<70)&(v.max(2)<90)))   # 검정이거나 배경 남색에 가까운 흐린 선
    a[dark&(v.sum(2)>=60)]=LINE
    outer=flood(~op|dark,[(0,0)])&dark; inner=op&~outer
    drop=outer&~near(inner); a[drop]=0; op=a[...,3]>0
    add=~op&near(op&~(outer&~drop),False); a[add]=LINE
    ys,xs=np.where(a[...,3]>0); return a[ys.min():ys.max()+1,xs.min():xs.max()+1],int(drop.sum()),int(add.sum())
k=sys.argv[1]; X0=int(sys.argv[2]) if len(sys.argv)>2 else 84; Y0=int(sys.argv[3]) if len(sys.argv)>3 else 40
# Gemini는 펫을 격자와 다른 칸 크기로 그릴 때가 있다 -> 덩어리마다 실제 칸 크기(간격·시작점)를 찾아 읽는다.
im=np.asarray(Image.open(f"out/{k}.png").convert("RGB")).astype(int)
if im.shape[1]/im.shape[0]<2.45: C,R=250,104     # 새 입력: 오른쪽 30칸·아래 16칸 여백(워터마크가 펫에 안 닿음)
bx=im.shape[1]/C; by=im.shape[0]/R
if R==104: im[int(90*by):]=BG; im[int(70*by):,int(226*bx):]=BG; im=im[int(Y0*by):,int(X0*bx):]
else: im=im[int(Y0*by):,int(X0*bx):]; im[int(im.shape[0]*.55):,int(im.shape[1]-17*bx):]=BG   # 워터마크 자리
bgp=flood(np.pad(np.abs(im-BG).sum(2)<40,1,constant_values=True),[(0,0)])[1:-1,1:-1]; opp=~bgp
cols=opp.any(0); runs=[]; x=0; G=int(2.5*bx)
while x<len(cols):
    if cols[x]:
        e=x
        while e<len(cols) and cols[e:e+G].any(): e+=1
        if opp[:,x:e].sum()>=60*bx*bx: runs.append((x,e))
        x=e
    else: x+=1
def pitch(e):
    best=None
    for p in np.arange(float(os.environ.get("PMIN",6.0)),float(os.environ.get("PMAX",13))+.01,0.05):   # PMAX: 두 배 간격으로 잘못 잡힐 때 위를 막는다
        for ph in np.arange(0,p,0.5):
            i=np.round(np.arange(ph,len(e)-1,p)).astype(int); sc=e[i].mean()
            if best is None or sc>best[0]: best=(sc,p,ph)
    return best[1],best[2]
out=[]
for i,(a,b) in enumerate(runs,1):
    ys=np.where(opp[:,a:b].any(1))[0]; y0,y1=max(ys.min()-2,0),min(ys.max()+3,im.shape[0]); a,b=max(a-2,0),min(b+2,im.shape[1]); t=im[y0:y1,a:b]
    ex=np.abs(np.diff(t,axis=1)).sum((0,2)).astype(float); ey=np.abs(np.diff(t,axis=0)).sum((1,2)).astype(float)
    px,phx=pitch(ex); py,phy=pitch(ey); p=(px+py)/2
    xs=np.arange(phx+1-px,t.shape[1],px); yy=np.arange(phy+1-py,t.shape[0],py); g=np.zeros((len(yy),len(xs),3),int); m=np.zeros((len(yy),len(xs)),bool)
    for r,cy in enumerate(yy):
        for c,cx in enumerate(xs):
            q=t[max(int(cy+.3*py),0):max(int(cy+.7*py)+1,0),max(int(cx+.3*px),0):max(int(cx+.7*px)+1,0)]   # 음수 끝은 뒤에서부터 잘라 엉뚱한 색을 읽는다
            if q.size: g[r,c]=np.median(q.reshape(-1,3),0); m[r,c]=True
    bg=flood(np.pad((np.abs(g-BG).sum(2)<16)|~m,1,constant_values=True),[(0,0)])[1:-1,1:-1]; mm=~bg
    cs=[]; seen=np.zeros_like(mm)   # 떠 있는 조각(불꽃·불씨)도 살린다: 가장 큰 덩어리에서 4칸 안에 있는 4칸 이상 덩어리
    for y,x in zip(*np.where(mm)):
        if seen[y,x]: continue
        c=flood(mm,[(y,x)]); seen|=c; cs.append(c)
    big=max(cs,key=lambda c:c.sum()); by_,bx_=np.where(big); box=np.zeros_like(mm); box[max(by_.min()-4,0):by_.max()+5,max(bx_.min()-4,0):bx_.max()+5]=True
    mm=big.copy()
    for c in cs:
        if c is not big and c.sum()>=4 and (c&box).any(): mm|=c
    ys,xs2=np.where(mm); s=np.zeros(mm.shape+(4,),np.uint8); s[mm]=np.concatenate([g[mm],np.full((mm.sum(),1),255)],1); s=s[ys.min():ys.max()+1,xs2.min():xs2.max()+1]
    Image.fromarray(s).save(f"pet/raw-{k}-{i}.png"); s,d,ad=outline(s)
    Image.fromarray(s).save(f"pet/{k}-{i}.png"); out.append(s); print(k,i,"칸",round(px,2),round(py,2),"폭",s.shape[1],"키",s.shape[0],"선 뺌",d,"선 더함",ad)
h=Image.open("/mnt/d/kbridge/camp-work-20261202/knee/sit-m1.png").convert("RGBA"); W=h.width+sum(o.shape[1] for o in out)+8*(len(out)+2); H=max(h.height,max(o.shape[0] for o in out))+10
sh=Image.new("RGBA",(W,H),(16,20,36,255)); x=8; sh.alpha_composite(h,(x,H-5-h.height)); x+=h.width+8
for o in out: sh.alpha_composite(Image.fromarray(o),(x,H-5-o.shape[0])); x+=o.shape[1]+8
sh.convert("RGB").resize((W*8,H*8),Image.NEAREST).save(f"pet/view-{k}.png")
