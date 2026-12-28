# fix_z.py : 구역 장식 마무리 손질 — 떠 있는 부스러기(14칸 이하)를 걷고, 그림 안에 뚫린 작은 구멍(16칸 이하)을 옆 칸 색으로 메운다
from PIL import Image
from float import floats
def holes(im):
    A=im.getchannel('A').load(); seen=set(); res=[]
    for y0 in range(366):
        for x0 in range(498):
            if A[x0,y0] or (x0,y0) in seen: continue
            st=[(x0,y0)]; seen.add((x0,y0)); c=[]; open_=False
            while st:
                x,y=st.pop(); c.append((x,y))
                for u,v in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                    if not (0<=u<498 and 0<=v<366): open_=True; continue
                    if not A[u,v] and (u,v) not in seen: seen.add((u,v)); st.append((u,v))
            if not open_ and len(c)<=16: res.append(c)
    return res
for z in ['dark','crystal','ice','lava','moss','throne2']:
    im=Image.open(f'z-{z}.png').convert('RGBA').resize((498,366),Image.NEAREST); n=0
    for f in floats(im):
        if len(f)<=14:
            n+=1
            for q in f: im.putpixel(q,(0,0,0,0))
    hs=holes(im)
    for c in hs:
        for x,y in sorted(c): im.putpixel((x,y),im.getpixel((x-1,y)) if im.getpixel((x-1,y))[3] else im.getpixel((x,y+1)))
    print(z,'specks',n,'holes',len(hs),[min(c) for c in hs][:10])
    im.resize((996,732),Image.NEAREST).save(f'z-{z}.png')
