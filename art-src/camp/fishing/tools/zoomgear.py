# 확대 창의 찌 바꾸기: 확정 찌 조각(zoom-float.png)에서 찌 칸만 새 그림으로 바꾼다. 줄과 물결은 확정본 그대로.
import sys, os, numpy as np
from PIL import Image
W='/mnt/d/kbridge/camp-water-20261222/out/'
def cells(f,cw=240,ch=135):
    g=np.array(Image.open(W+f).convert('RGB')).astype(int); kx=g.shape[1]/cw; ky=g.shape[0]/ch
    return np.array([[np.median(g[int((y+.5)*ky)-1:int((y+.5)*ky)+2,int((x+.5)*kx)-1:int((x+.5)*kx)+2].reshape(-1,3),axis=0) for x in range(cw)] for y in range(ch)]).astype(int)
old=cells('zoom.png'); bg=np.array(Image.open('zoom-bg.png').convert('RGB')).astype(int); conf=np.array(Image.open('zoom-float.png').convert('RGBA'))
H,Wd=old.shape[:2]; yy,xx=np.mgrid[0:H,0:Wd]
for name in sys.argv[1:]:
    new=cells(f'f-{name}.png'); m=(np.abs(new-old).sum(2)>60)&(xx<200)
    keep=np.zeros_like(m); st=[p for p in zip(*np.where(m&(abs(xx-Wd/2)<Wd*.08)&(abs(yy-H*.55)<H*.15)))]
    for p in st: keep[p]=True
    while st:                                           # 가운데 찌에서 이어진 바뀐 칸만
        y,x=st.pop()
        for dy in(-1,0,1):
            for dx in(-1,0,1):
                a,b=y+dy,x+dx
                if 0<=a<H and 0<=b<Wd and m[a,b] and not keep[a,b]: keep[a,b]=True; st.append((a,b))
    out=conf.copy(); water=(keep|((np.abs(new-old).sum(2)>60)&(xx<200)))&(np.abs(new-bg).sum(2)<40)   # 옛 찌가 있던 자리가 물이 된 칸은 비운다(떨어진 칸 포함)
    out[keep,:3]=new[keep]; out[keep,3]=255; out[water]=0
    o=out.astype(int); red=(o[:,:,3]>0)&(o[:,:,0]-o[:,:,2]>15)&(o[:,:,1]<o[:,:,0]*.6)&(o[:,:,0]<110)   # 옛 빨간 찌의 어두운 찌꺼기
    out[(o[:,:,3]>0)&(o[:,:,0]-o[:,:,2]>15)&(o[:,:,1]<o[:,:,0]*.6)&~keep]=0   # 확정본에서 온 옛 빨간 칸은 밝기와 상관없이
    for y,x in zip(*np.where(red&keep)):
        if (out[max(0,y-1):y+2,max(0,x-1):x+2,3]>0).sum()<=3: out[y,x]=0                                # 물 위에 홀로 남은 칸만
    Image.fromarray(out).save(f'zoom-float-{name}.png'); ys,xs=np.where(keep); print(name,'changed',keep.sum(),'bbox',xs.min(),ys.min(),xs.max(),ys.max(),'to water',water.sum())
    c=Image.fromarray(bg.astype(np.uint8)).convert('RGBA'); c.alpha_composite(Image.fromarray(out)); c.crop((0,30,240,125)).resize((960,380),Image.NEAREST).save(f'zoom-{name}-check.png')
