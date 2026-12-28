# float.py : 위·아래·옆 덩어리와 이어지지 않고 떠 있는 조각 찾기 (8방향 연결)
from PIL import Image
def floats(im):
    im=im.convert('RGBA')
    if im.height!=366: im=im.resize((im.width//2,366),Image.NEAREST)
    w=im.width; A=im.getchannel('A').load(); seen=set(); out=[]
    for y0 in range(366):
        for x0 in range(w):
            if A[x0,y0]<=40 or (x0,y0) in seen: continue
            st=[(x0,y0)]; seen.add((x0,y0)); comp=[]
            while st:
                x,y=st.pop(); comp.append((x,y))
                for dx in (-1,0,1):
                    for dy in (-1,0,1):
                        u,v=x+dx,y+dy
                        if 0<=u<w and 0<=v<366 and A[u,v]>40 and (u,v) not in seen: seen.add((u,v)); st.append((u,v))
            ys=[c[1] for c in comp]; xs=[c[0] for c in comp]
            if min(ys)<=21 or max(ys)>=364 or min(xs)<=1 or max(xs)>=w-2: continue
            out.append(comp)
    return out
if __name__=='__main__':
    for z in ['dark','crystal','ice','lava','moss','throne2']:
        for s in ['','spring','summer','autumn','halloween','winter','xmas']:
            f=floats(Image.open(f'c-{z}-{s}.png' if s else f'z-{z}.png'))
            print(z,s or '-',len(f),'cells',sum(map(len,f)),sorted([(min(c)[0],min(q[1] for q in c),len(c)) for c in f if len(c)>=8],key=lambda t:-t[2])[:8])
