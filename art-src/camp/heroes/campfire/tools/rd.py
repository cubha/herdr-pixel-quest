# 한쪽 무릎 세워 앉기 읽기(이름별 머리, 모험가만 knee/sit-<n>.png): 180x84 격자 -> 오른쪽 장면만 떼고(남색과 이어진 칸만 배경) 모험가 머리를 확정본으로 덮는다. ex/scene-<k>.png, 모음 ex/choices.png
import sys, numpy as np
sys.path.insert(0,"/mnt/d/kbridge/camp-work-20261201/tools")
from grid import read
from PIL import Image
exec(open("fire.py").read().split("def cut(")[0])
out=[]
for k in sys.argv[1:]:
    n=k; a=np.asarray(Image.open(H+n+".png").convert("RGBA"))
    g=np.asarray(read(f"ex/outD-{k}.png",180,84).convert("RGB")).astype(int); Image.fromarray(g.astype(np.uint8)).save(f"knee/g-{k}.png")
    g=g[:,48:]; bg=flood(np.pad(np.abs(g-BG).sum(2)<14,1,constant_values=True),[(0,0)])[1:-1,1:-1]
    op=~bg; op[70:,-22:]=False; lab=np.zeros(op.shape,bool)
    for y,x in zip(*np.where(op)):                      # 12칸 미만 부스러기는 버림
        if lab[y,x]: continue
        c=flood(op,[(y,x)]); lab|=c
        if c.sum()<12: op&=~c
    s=np.zeros(g.shape[:2]+(4,),np.uint8); s[op]=np.concatenate([g[op],np.full((op.sum(),1),255)],1)
    ys,xs=np.where(op); s=np.pad(s[ys.min():ys.max()+1,xs.min():xs.max()+1],((P,P),(P,P),(0,0))); Image.fromarray(s).save(f"knee/raw-{k}.png")
    hm=(a[...,3]>0)&(np.arange(a.shape[0])[:,None]<CHIN); hy,hx=np.where(hm); A=a.astype(int); S=s.astype(int); best=None
    cy,cx=np.where(hm&(np.arange(a.shape[0])[:,None]>=12))
    for dy in range(P-4,P+30):
        for dx in range(P-8,P+24):
            yy,xx=cy+dy,cx+dx; ok=(yy<s.shape[0])&(xx<s.shape[1])
            c=((np.abs(A[cy[ok],cx[ok],:3]-S[yy[ok],xx[ok],:3]).sum(1)<40)&(S[yy[ok],xx[ok],3]>0)).sum()
            if best is None or c>best[0]: best=(c,dy,dx)
    c,dy,dx=best; col=np.arange(s.shape[1])[None,:]
    old=(s[...,3]>0)&(np.arange(s.shape[0])[:,None]<CHIN+dy)&(col<dx+a.shape[1]+3)
    o=s.copy(); o[old]=0; o[hy+dy,hx+dx]=a[hy,hx]
    opq=o[...,3]>0; lit=opq&(o[...,:3].astype(int).sum(2)>=60); nb=np.zeros_like(opq)
    nb[1:]|=lit[:-1]; nb[:-1]|=lit[1:]; nb[:,1:]|=lit[:,:-1]; nb[:,:-1]|=lit[:,1:]
    m=nb&~opq&(np.arange(s.shape[0])[:,None]<dy+31)&(col<dx+a.shape[1]+3); o[m]=LINE
    yy,xx=np.where(o[...,3]>0); o=o[yy.min():yy.max()+1,xx.min():xx.max()+1]; Image.fromarray(o).save(f"knee/scene-{k}.png"); out.append((k,o))
    e=~(o[...,3]>0).any(0); x0=next(x for x in range(20,o.shape[1]-2) if e[x:x+3].all()); h=o[:,:x0]; yy=np.where((h[...,3]>0).any(1))[0]; h=h[yy.min():yy.max()+1]; Image.fromarray(h).save(f"knee/sit-{k}.png"); print(k,"모험가",h.shape[1],h.shape[0])
    print(k,"맞은 칸",c,"/",len(cy),"옮김",dy-P,dx-P,"지운",old.sum(),"선",m.sum(),"크기",o.shape[1],o.shape[0])
W=max(o.shape[1] for _,o in out)+12; Hh=max(o.shape[0] for _,o in out)+10
sh=Image.new("RGBA",(W,Hh*len(out)),(16,20,36,255))
for i,(k,o) in enumerate(out): sh.alpha_composite(Image.fromarray(o),(6,i*Hh+Hh-5-o.shape[0]))
sh.convert("RGB").resize((W*6,Hh*len(out)*6),Image.NEAREST).save("knee/scenes.png")
