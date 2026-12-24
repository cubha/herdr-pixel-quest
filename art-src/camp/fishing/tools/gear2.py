# 확정 장면은 그대로 두고 조각만: 낚싯대는 rod-m3.png와 같은 캔버스(59x63)의 새 낚싯대, 찌는 확정 줄에 찌만 바꾼 조각.
import sys, numpy as np
sys.path.insert(0,'/mnt/d/kbridge/camp-water-20261222'); import os; os.chdir('/mnt/d/kbridge/camp-water-20261222')
import scene as S
from PIL import Image
os.chdir('/mnt/d/kbridge/fishmock'); W='/mnt/d/kbridge/camp-water-20261222/'
sit,rod,legx,seat,tip=S.hero('m3'); ox,oy=S.EDGE_X-3-legx,S.LEDGE_Y-seat
nr=Image.fromarray(S.bg).convert('RGBA'); nr.alpha_composite(sit,(ox,oy)); nr.convert('RGB').save('scene-norod.png')   # 배경 + 앉은 모험가(낚싯대 없음)
NR=np.array(nr.convert('RGB')).astype(int); conf=np.array(Image.open(W+'float-piece.png').convert('RGBA'))
X0,Y0,X1,Y1=70,24,190,112; H,Wd=Y1-Y0,X1-X0; yy,xx=np.mgrid[0:135,0:240]
ax,ay,bx,by=22+X0,46+Y0,51+X0,13+Y0; t=np.clip(((xx-ax)*(bx-ax)+(yy-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2),0,1); rodzone=np.hypot(xx-(ax+t*(bx-ax)),yy-(ay+t*(by-ay)))<=5
for n in (2,3,4):
    g=np.array(Image.open(W+f'out/g{n}.png').convert('RGB')).astype(int); kx=g.shape[1]/Wd; ky=g.shape[0]/H
    full=NR.copy()
    for y in range(H):
        for x in range(Wd):
            cy,cx=int((y+.5)*ky),int((x+.5)*kx); full[y+Y0,x+X0]=np.median(g[cy-1:cy+2,cx-1:cx+2].reshape(-1,3),axis=0)
    # 낚싯대: 낚싯대 없는 장면과 달라진 칸 (낚싯대 선분 둘레만)
    k=(np.abs(full-NR).sum(2)>40)&rodzone; out=np.zeros((63,59,4),np.uint8); ys,xs=np.where(k)
    ok=(ys-oy>=0)&(ys-oy<63)&(xs-ox>=0)&(xs-ox<59); out[ys[ok]-oy,xs[ok]-ox,:3]=full[ys[ok],xs[ok]]; out[ys[ok]-oy,xs[ok]-ox,3]=255
    Image.fromarray(out).save(f'rod-m3-{n}.png'); print(n,'rod',ok.sum(),'cells, outside canvas',(~ok).sum())
    # 찌: 확정 줄은 두고 찌 칸만 바꾼다
    base=np.array(Image.open(W+'noline-m3-1x.png').convert('RGB')).astype(int)
    box=(xx>=122)&(xx<=142)&(yy>=78)&(yy<=97); d=(np.abs(full-base).sum(2)>90)&box
    rows=[y for y in range(78,98) if d[y].sum()>=2]; top=min(rows)                 # 한 칸 폭(줄)만 있는 윗줄은 뺀다
    d&=yy>=top
    fp=conf.copy(); fp[(yy>=top)&box]=0; fp[d,:3]=full[d]; fp[d,3]=255
    Image.fromarray(fp).save(f'float-{n}.png'); print(n,'float top',top,'cells',d.sum())
    c=nr.copy(); c.alpha_composite(Image.open(f'rod-m3-{n}.png'),(ox,oy)); c.alpha_composite(Image.fromarray(fp)); c.crop((X0,Y0,X1,Y1)).resize((720,528),Image.NEAREST).save(f'gear{n}-check.png')
print('offset',ox,oy)
