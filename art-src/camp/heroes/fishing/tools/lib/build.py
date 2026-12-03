# 한 명씩 받은 결과를 격자로 읽고, 한 명당 색을 N가지(+검정)로 묶어 열 명을 한 장에 모은다. 그림을 새로 그리지는 않는다.
import sys, numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0,"tools"); from grid import read
N=int(sys.argv[1]); BG=(16,20,36)
SRC={"M":["h-M0","h-M1","h-M2","h-M3","h-M4"],"F":["h-F0","h-F1","h-F2b","h-F3","h-F4"]}
def snap(c):
    a=np.asarray(c).astype(int); H,W=a.shape[:2]
    near=(a[...,2]>=24)&(a[...,0]<40)&(a[...,1]<45)&(a[...,2]<70)   # 배경색에 가까운 칸
    bg=np.zeros((H,W),bool); st=[(y,x) for y in range(H) for x in (0,W-1)]+[(y,x) for x in range(W) for y in (0,H-1)]
    while st:                                                        # 가장자리와 이어진 것만 배경
        y,x=st.pop()
        if 0<=y<H and 0<=x<W and near[y,x] and not bg[y,x]:
            bg[y,x]=True; st+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
    blk=(a.sum(2)<70)&~bg; body=~bg&~blk
    p=Image.fromarray(a[body].astype("uint8").reshape(1,-1,3)).quantize(N,method=Image.Quantize.MAXCOVERAGE,kmeans=8,dither=Image.Dither.NONE)
    q=a.copy(); q[body]=np.asarray(p.convert("RGB")).reshape(-1,3); q[blk]=(8,5,12); q[bg]=BG
    ys,xs=np.where(~bg); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    return Image.fromarray(q.astype("uint8")).crop((x0,y0,x1,y1)), len(set(map(tuple,q[body])))
out=Image.new("RGB",(220,108),BG)
for r,s in enumerate("MF"):
    for i,f in enumerate(SRC[s]):
        im,n=snap(read(f"out/{f}.png",104,64).crop((40,0,92,56)))
        print(f,im.size,n); assert im.width<=44 and im.height<=54,f
        out.paste(im,(i*44+(44-im.width)//2, r*54+52-im.height))
out.save(f"heroes-pet{N}-1x.png"); out.resize((1320,648),Image.NEAREST).save(f"heroes-pet{N}.png")
