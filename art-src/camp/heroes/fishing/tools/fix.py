# 마무리: 몸 안에 갇힌 작은 빈 칸(시안의 남색 그늘이 배경으로 읽힌 것)을 원래 남색으로 메운다. 바깥과 이어진 틈은 그대로 둔다.
import sys, numpy as np
from PIL import Image
def holes(p, cap=8):
    a=np.asarray(Image.open(p).convert("RGBA")).copy(); t=np.pad(a[...,3]==0,1,constant_values=True)
    seen=np.zeros_like(t); n=0; comps=[]
    for y0,x0 in zip(*np.where(t)):
        if seen[y0,x0]: continue
        st=[(y0,x0)]; seen[y0,x0]=True; c=[]
        while st:
            y,x=st.pop(); c.append((y,x))
            for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
                yy,xx=y+dy,x+dx
                if 0<=yy<t.shape[0] and 0<=xx<t.shape[1] and t[yy,xx] and not seen[yy,xx]: seen[yy,xx]=True; st.append((yy,xx))
        comps.append(c)
    for c in comps:
        if (0,0) in c: continue
        m=np.zeros(a.shape[:2],bool)
        for y,x in c: m[y-1,x-1]=True
        if m.sum()<=cap: a[m]=(16,20,36,255); n+=m.sum()
        else: print("  큰 틈 그대로",p,m.sum(),"칸")
    Image.fromarray(a).save(p); return n
if __name__=="__main__":
    for n in sys.argv[1:]: print(n,"메운 칸",holes(f"pose2/sit-{n}.png"))
