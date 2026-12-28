# props_mk.py : Gemini 소품 원본(격자보다 잘게 그려짐)을 칸으로 다시 읽는다.
#  칸 중앙 한 점이 아니라 칸 안에서 가장 많은 색을 고르고, 칸의 30% 이상이 그림이면 채운다
#  -> 가는 줄기·가지가 끊기지 않는다(떠 보이던 원인). 크기는 cell(원본 px/칸)로 조절.
import sys
from PIL import Image
from collections import Counter
W='/mnt/d/kbridge/winter/'
iskey=lambda p: p[1]>140 and p[2]>140 and p[1]-p[0]>60 and p[2]-p[0]>60
def read(path,cell,mul=0.9,fill=0.3):
    im=Image.open(path).convert('RGB'); px=im.load(); w,h=im.size; cw,ch=int(w/cell),int(h/cell)
    out=Image.new('RGBA',(cw,ch),(0,0,0,0)); o=out.load()
    for cy in range(ch):
        for cx in range(cw):
            ps=[px[x,y] for y in range(int(cy*cell),int((cy+1)*cell)) for x in range(int(cx*cell),int((cx+1)*cell))]
            art=[p for p in ps if not iskey(p) and not (p[1]-p[0]>25 and p[2]-p[0]>25 and p[0]<150)]   # 청록 번짐도 그림에서 뺀다
            if len(art)<fill*len(ps): continue
            b=Counter((p[0]>>4,p[1]>>4,p[2]>>4) for p in art).most_common(1)[0][0]
            g=[p for p in art if (p[0]>>4,p[1]>>4,p[2]>>4)==b]
            o[cx,cy]=tuple(min(255,int(sum(p[i] for p in g)/len(g)*mul)) for i in range(3))+(255,)
    return out
def comps(im,gap=2):                       # 떨어진 소품끼리 나누기(gap칸 이내는 한 덩어리)
    A=im.getchannel('A').load(); w,h=im.size; seen=set(); res=[]
    for y0 in range(h):
        for x0 in range(w):
            if not A[x0,y0] or (x0,y0) in seen: continue
            st=[(x0,y0)]; seen.add((x0,y0)); c=[]
            while st:
                x,y=st.pop(); c.append((x,y))
                for dx in range(-gap,gap+1):
                    for dy in range(-gap,gap+1):
                        u,v=x+dx,y+dy
                        if 0<=u<w and 0<=v<h and A[u,v] and (u,v) not in seen: seen.add((u,v)); st.append((u,v))
            if len(c)>=25: res.append(c)
    return res
def boxes(im,rows):
    cs=comps(im); bs=[(min(x for x,_ in c),min(y for _,y in c),max(x for x,_ in c)+1,max(y for _,y in c)+1) for c in cs]
    bs.sort(key=lambda b:(b[1]+b[3])/2); n=len(bs)//rows
    return [sorted(bs[r*n:(r+1)*n],key=lambda b:b[0]) for r in range(rows)]
if __name__=='__main__':
    m=read(W+'s-minis2.png',1309/249)
    for r,s in enumerate(['spring','summer','autumn','halloween']):
        for k in range(6):
            cx,cy=24+38*k,22+32*r; c=m.crop((cx-18,cy-15,cx+18,cy+16)); bb=c.getbbox()
            if not bb: continue
            c=c.crop(bb)
            c.save(f'mini-{s}-{k+1}.png'); print(s,k+1,c.size)
    p=read(W+'s-props2.png',1309/249)
    for s,b in zip(['spring','summer','autumn','halloween','winter','xmas'],boxes(p,1)[0]): p.crop(b).save(f'prop-{s}.png'); print(s,b)
