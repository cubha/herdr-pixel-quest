# 확대 찌: Gemini 두 장(찌 있음 / 배경만)을 Pixel Fixer 표준으로 칸으로 되돌리고, 달라진 칸만 찌 조각으로 뗀다.
import os, io, json, base64, urllib.request, numpy as np
from PIL import Image
for l in open('/mnt/d/workspace/herdr-pixel-quest/.env'): k,v=l.strip().split('=',1); os.environ[k]=v
W='/mnt/d/kbridge/camp-water-20261222/out/'
def fix(n):
    if os.path.exists(f'out/{n}-fix.png'): return Image.open(f'out/{n}-fix.png').convert('RGB')
    b=io.BytesIO(); Image.open(W+n+'.png').convert('RGB').save(b,'JPEG',quality=96)
    r=urllib.request.Request('https://api.retrodiffusion.ai/v1/pixel-fixer/standard',json.dumps({'input_image':base64.b64encode(b.getvalue()).decode()}).encode(),{'X-RD-Token':os.environ['RD_API_KEY'],'Content-Type':'application/json','User-Agent':'curl/8'})
    d=json.load(urllib.request.urlopen(r,timeout=120)); im=Image.open(io.BytesIO(base64.b64decode(d['base64_images'][0]))).convert('RGB'); im.save(f'out/{n}-fix.png'); return im
a=fix('zoom'); b=fix('zoom-bg'); print(a.size,b.size)
if a.size!=b.size: b=b.resize(a.size,Image.NEAREST)
A=np.array(a).astype(int); B=np.array(b).astype(int); d=np.abs(A-B).sum(2); print('diff>60 cells',(d>60).sum(),'of',d.size)
m=d>60; H,Wd=m.shape; keep=np.zeros_like(m); n=0
# 가운데 찌에서 시작해 이어진 칸만 (8방향)
ys0,xs0=np.where(m&(np.abs(np.arange(Wd)[None,:]-Wd/2)<Wd*.08)&(np.abs(np.arange(H)[:,None]-H*.6)<H*.1)); st=list(zip(ys0,xs0))
for p in st: keep[p]=True
while st:
    y,x=st.pop()
    for dy in(-1,0,1):
        for dx in(-1,0,1):
            yy,xx=y+dy,x+dx
            if 0<=yy<H and 0<=xx<Wd and m[yy,xx] and not keep[yy,xx]: keep[yy,xx]=True; st.append((yy,xx))
# 찌 안쪽 구멍 메우기: 가로줄마다 양 끝 사이를 채운다 (찌 몸통 높이에서만)
for y in range(H):
    xs=np.where(keep[y])[0]
    if len(xs)>6: keep[y,xs.min():xs.max()+1]=True
ys,xs=np.where(keep); print('float bbox',xs.min(),ys.min(),xs.max(),ys.max(),'cells',keep.sum(),'components',n)
out=np.zeros((*keep.shape,4),np.uint8); out[keep,:3]=A[keep]; out[keep,3]=255
Image.fromarray(out).save('zoom-float.png'); b.save('zoom-bg.png')
c=b.convert('RGBA'); c.alpha_composite(Image.fromarray(out)); k=max(1,1344//a.size[0]); c.resize((a.size[0]*k,a.size[1]*k),Image.NEAREST).save('zoom-check.png')
Image.fromarray(out).resize((a.size[0]*k,a.size[1]*k),Image.NEAREST).save('zoom-float-check.png')
