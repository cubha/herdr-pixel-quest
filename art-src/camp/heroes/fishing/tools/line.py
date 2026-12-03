# 확정본에 쓴 것과 같은 보완(sheet.py hairline): 밝은 칸이 배경에 바로 닿은 곳에만 바깥쪽으로 어두운 선 한 칸. edge.py 뒤 맨 마지막.
import sys, numpy as np
from PIL import Image
LINE=(10,8,16,255)
for n in sys.argv[1:]:
    a=np.pad(np.asarray(Image.open(f"pose2/sit-{n}.png").convert("RGBA")),((1,1),(1,1),(0,0))); r=np.pad(np.asarray(Image.open(f"pose2/rod-{n}.png").convert("RGBA")),((1,1),(1,1),(0,0)))
    op=a[...,3]>0; lit=op&(a[...,:3].astype(int).sum(2)>=60); nb=np.zeros_like(op)
    nb[1:]|=lit[:-1]; nb[:-1]|=lit[1:]; nb[:,1:]|=lit[:,:-1]; nb[:,:-1]|=lit[:,1:]
    m=nb&~op&(r[...,3]==0); m[31:]=False
    a[m]=LINE; ys,xs=np.where(a[...,3]>0|(r[...,3]>0)); y0,x0=ys.min(),xs.min(); ys,xs=np.where((a[...,3]>0)|(r[...,3]>0))
    y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    Image.fromarray(a[y0:y1,x0:x1]).save(f"pose2/sit-{n}.png"); Image.fromarray(r[y0:y1,x0:x1]).save(f"pose2/rod-{n}.png"); print(n,"선 추가",m.sum(),"캔버스",x1-x0,y1-y0)
