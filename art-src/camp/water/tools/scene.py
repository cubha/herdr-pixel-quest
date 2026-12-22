# 물가 장면 조립: Gemini 배경(인물 없음)을 240x135칸으로 읽고 확정 모험가(앉음+낚싯대)·펫을 칸 그대로 얹는다.
import sys, numpy as np
from PIL import Image, ImageDraw
A='/mnt/d/workspace/herdr-pixel-quest/art-src/camp/'
W,H=240,135
src=np.array(Image.open('out/2.png').convert('RGB')).astype(int); k=src.shape[1]/W
bg=np.zeros((H,W,3),np.uint8)
for y in range(H):
    for x in range(W):
        cy,cx=int((y+.5)*k),int((x+.5)*k)
        bg[y,x]=np.median(src[cy-1:cy+2,cx-1:cx+2].reshape(-1,3),axis=0)
bg[107:121,211:226]=bg[121:135,211:226]          # 워터마크 자리는 바로 아래 물로 덮음
Image.fromarray(bg).save('bg-1x.png')
LEDGE_Y,EDGE_X,SURF=76,88,97
def hero(n):
    sit=Image.open(A+f'heroes/fishing/sit-{n}.png').convert('RGBA'); rod=Image.open(A+f'heroes/fishing/rod-{n}.png').convert('RGBA')
    a=np.array(sit)[:,:,3]>0; ys=np.where(a.any(1))[0]; bot=ys.max()
    legx=np.where(a[bot-6:bot+1].any(0))[0].min()                       # 늘어뜨린 다리의 왼쪽 끝
    seat=max(y for y in ys if np.where(a[y])[0].min()<legx-6)            # 다리보다 왼쪽으로 몸이 있는 가장 아래 줄 = 앉은 자리
    tip=np.array(rod)[:,:,3]>0; ty=np.where(tip.any(1))[0].min(); tx=np.where(tip[ty])[0].max()
    return sit,rod,legx,seat,(tx,ty)
def scene(n,pet=None,line=True):   # 물가에는 펫을 두지 않는다(사용자, 2026-12-22)
    c=Image.fromarray(bg).convert('RGBA')
    sit,rod,legx,seat,tip=hero(n)
    ox,oy=EDGE_X-3-legx,LEDGE_Y-seat
    if pet:
        p=Image.open(A+f'pets/{pet}.png').convert('RGBA'); p=p.crop(p.getbbox())
        c.alpha_composite(p,(ox-p.width+2,LEDGE_Y+1-p.height))
    c.alpha_composite(sit,(ox,oy))
    if line:
     d=ImageDraw.Draw(c); tx,ty=ox+tip[0],oy+tip[1]; fx=tx+26          # 낚싯줄·찌는 자리 표시용(코드로 그린 임시)
     d.line([(tx,ty),(fx,SURF-3)],fill=(170,176,190,255))
     d.rectangle([fx-1,SURF-3,fx+1,SURF-2],fill=(214,60,52,255)); d.rectangle([fx-1,SURF-1,fx+1,SURF],fill=(236,232,220,255))
    c.alpha_composite(rod,(ox,oy))
    return c
if __name__=='__main__':
    for n in sys.argv[1:] or ['m3']:
        s=scene(n); s.save(f'scene-{n}-1x.png'); s.resize((W*5,H*5),Image.NEAREST).save(f'scene-{n}.png')
