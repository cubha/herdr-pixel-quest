# 명암 다시 입힌 결과 읽기: out3/re-<k>.png 칸 색을 읽어, 확정 펫의 윤곽 안쪽 칸에만 얹는다. 외곽선·눈·입(어두운 칸)은 확정본 그대로.
import json, os, sys, numpy as np
from PIL import Image
from tone import lab
k=sys.argv[1]; P='/mnt/d/workspace/herdr-pixel-quest/art-src/camp/pets/'
im=np.asarray(Image.open(f'out3/re-{k}.png').convert('RGB')).astype(int); px=im.shape[1]/200; py=im.shape[0]/80
g=np.zeros((80,200,3),np.uint8)
for r in range(80):
    for c in range(200):
        q=im[int((r+.3)*py):int((r+.7)*py)+1,int((c+.3)*px):int((c+.7)*px)+1]; g[r,c]=np.median(q.reshape(-1,3),0)
Image.fromarray(g).save(f'raw-re-{k}.png')
for s,(x,y,w,h) in json.load(open(f'in3/re-{k}.json')).items():
    a=np.asarray(Image.open((f'star/star-{s}.png' if k=='star' else P+f'{k}-{s}.png')).convert('RGBA')).copy(); L=lab(a[...,:3].astype(float))[...,0]
    put=(a[...,3]>0)&(L>22)
    if os.environ.get('RING'):  # 외곽선 바로 안쪽의 어두운 둘째 겹(불씨 정령)도 새 색으로 바꾼다. 눈·입(테두리에서 떨어진 어두운 칸)은 그대로.
        A=a[...,3]>0; Ap=np.pad(A,1); e=Ap&~(np.roll(Ap,1,0)&np.roll(Ap,-1,0)&np.roll(Ap,1,1)&np.roll(Ap,-1,1)); nb=(np.roll(e,1,0)|np.roll(e,-1,0)|np.roll(e,1,1)|np.roll(e,-1,1))[1:-1,1:-1]; e=e[1:-1,1:-1]
        put|=A&~e&nb
    new=g[y:y+h,x:x+w]; nL=lab(new.astype(float))[...,0]
    print(k,s,'얹은 칸',int(put.sum()),'/',int((a[...,3]>0).sum()),'새 밝기 폭',round(float(np.percentile(nL[put],95)-np.percentile(nL[put],5))),'가장 밝은',round(float(nL[put].max())))
    a[...,:3][put]=new[put]; Image.fromarray(a).save(f'relit/{k}-{s}.png')
