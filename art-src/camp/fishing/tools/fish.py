# 물고기 시트(Gemini 4x3)를 칸으로 읽어 한 마리씩 뗀다. 배경(어두운 남색)과 이어진 칸은 투명.
import sys, numpy as np
from PIL import Image
W='/mnt/d/kbridge/camp-water-20261222/out/'
def cells(f,cw=240,ch=135):
    g=np.array(Image.open(W+f).convert('RGB')).astype(int); kx=g.shape[1]/cw; ky=g.shape[0]/ch
    return np.array([[np.median(g[int((y+.5)*ky)-1:int((y+.5)*ky)+2,int((x+.5)*kx)-1:int((x+.5)*kx)+2].reshape(-1,3),axis=0) for x in range(cw)] for y in range(ch)]).astype(np.uint8)
def cut(c,name):
    bg=np.median(c.reshape(-1,3),axis=0); m=np.abs(c.astype(int)-bg).sum(2)>36
    # 가장 큰 덩어리만 (8방향)
    H,Wd=m.shape; lab=np.zeros((H,Wd),int); best=(0,0); n=0
    for y0,x0 in zip(*np.where(m)):
        if lab[y0,x0]: continue
        n+=1; st=[(y0,x0)]; lab[y0,x0]=n; k=0
        while st:
            y,x=st.pop(); k+=1
            for dy in(-1,0,1):
                for dx in(-1,0,1):
                    yy,xx=y+dy,x+dx
                    if 0<=yy<H and 0<=xx<Wd and m[yy,xx] and not lab[yy,xx]: lab[yy,xx]=n; st.append((yy,xx))
        best=max(best,(k,n))
    k=lab==best[1]; ys,xs=np.where(k); out=np.zeros((H,Wd,4),np.uint8); out[k,:3]=c[k]; out[k,3]=255
    im=Image.fromarray(out).crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1)); im.save(f'fish/{name}.png'); return im
import os; os.makedirs('fish',exist_ok=True)
c=np.array(Image.open('fish/sheet-fix.png').convert('RGB')); sz=[]   # Pixel Fixer 표준이 찾은 256x144칸
for i in range(12):
    r,q=divmod(i,4); im=cut(c[r*48:(r+1)*48,q*64:(q+1)*64],f'f{i+1:02d}'); sz.append(im.size)
if os.path.exists(W+'fish12.png'):
    c2=cells('fish12.png',112,63); im=cut(c2,'f12'); sz[11]=im.size
print(sz)
sh=Image.new('RGBA',(4*68,3*50),(11,16,32,255))
for i in range(12):
    im=Image.open(f'fish/f{i+1:02d}.png'); r,q=divmod(i,4); sh.alpha_composite(im,(q*68+(68-im.width)//2,r*50+(50-im.height)//2))
sh.resize((sh.width*5,sh.height*5),Image.NEAREST).save('fish/check.png')
