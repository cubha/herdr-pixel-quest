# 찌·낚싯줄 조각 떼기: Gemini 결과를 120x88칸으로 읽고, 입력과 크게 달라진 밝은/붉은 칸만 남긴다.
import sys, numpy as np
from PIL import Image
name=sys.argv[1]; X0,Y0,X1,Y1=70,24,190,112
base=np.array(Image.open('noline-m3-1x.png').convert('RGB')).astype(int)[Y0:Y1,X0:X1]
g=np.array(Image.open(f'out/{name}.png').convert('RGB')).astype(int); kx=g.shape[1]/(X1-X0); ky=g.shape[0]/(Y1-Y0)
H,W=base.shape[:2]; cell=np.zeros((H,W,3),int)
for y in range(H):
    for x in range(W):
        cy,cx=int((y+.5)*ky),int((x+.5)*kx); cell[y,x]=np.median(g[cy-1:cy+2,cx-1:cx+2].reshape(-1,3),axis=0)
d=np.abs(cell-base).sum(2); lum=cell.sum(2); red=cell[:,:,0]-cell[:,:,2]
T=int(sys.argv[2]) if len(sys.argv)>2 else 330
keep=(d>90)&((lum>T)|(red>90)); keep[:, :36]=False; keep[80:,:]=False
out=np.zeros((135,240,4),np.uint8); ys,xs=np.where(keep)
out[ys+Y0,xs+X0,:3]=cell[ys,xs]; out[ys+Y0,xs+X0,3]=255
Image.fromarray(out).save(f'{name}-piece.png'); print(name,len(ys),'cells', xs.min()+X0,ys.min()+Y0,xs.max()+X0,ys.max()+Y0)
s=Image.open('noline-m3-1x.png').convert('RGBA'); s.alpha_composite(Image.fromarray(out)); s.save(f'scene-{name}-1x.png'); s.resize((1200,675),Image.NEAREST).save(f'scene-{name}.png')
