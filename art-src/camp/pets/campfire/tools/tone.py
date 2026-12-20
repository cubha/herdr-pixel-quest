# 톤 재기: 그림마다 외곽선(아주 어두운 칸)을 빼고 밝기 L·채도 C(Lab)의 분포를 본다.
import numpy as np, sys
from PIL import Image
def lab(rgb):
    c=rgb/255.; c=np.where(c>0.04045,((c+0.055)/1.055)**2.4,c/12.92)
    M=np.array([[0.4124,0.3576,0.1805],[0.2126,0.7152,0.0722],[0.0193,0.1192,0.9505]]); xyz=c@M.T/np.array([0.9505,1,1.089])
    f=np.where(xyz>0.008856,np.cbrt(xyz),7.787*xyz+16/116); return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
def stat(p):
    a=np.asarray(Image.open(p).convert('RGBA')).astype(float); m=a[...,3]>0; l=lab(a[...,:3][m]); L=l[:,0]; C=np.hypot(l[:,1],l[:,2]); k=L>12
    return L[k],C[k]
if __name__=='__main__':
    P='../camp-pet-20261209/set9/'
    ks=['slime','mushroom','bat','cat','ghost','ember','mimic','dragon','goldslime','owl','rooster','crownkit']
    rows=[('모험가','../camp-work-20261202/knee/sit-m1.png')]+[(f'{k}-{s}',P+f'{k}-{s}.png') for k in ks for s in (1,2,3)]+[(f'star-{s}',f'star/star-{s}.png') for s in (1,2,3)]
    import glob
    for g in ['m2','m3','m4','m5','f1','f3','f5']: rows.insert(1,('모험가 '+g,f'../camp-work-20261202/knee/sit-{g}.png'))
    print('이름           L중앙 L90  L99 | C중앙 C90  C99 | 밝고 선명(L>70&C>40)%')
    for n,p in rows:
        L,C=stat(p); print(f'{n:14s} {np.median(L):5.0f} {np.percentile(L,90):4.0f} {np.percentile(L,99):4.0f} | {np.median(C):5.0f} {np.percentile(C,90):4.0f} {np.percentile(C,99):4.0f} | {100*((L>70)&(C>40)).mean():5.1f}  {100*(L>80).mean():5.1f}')
    b=np.asarray(Image.open('raw-clean.png').convert('RGB')).astype(float)[:68,:180]; l=lab(b.reshape(-1,3)); L=l[:,0]; C=np.hypot(l[:,1],l[:,2])
    print('배경', np.median(L), np.percentile(L,90), np.percentile(L,99), '|', np.median(C), np.percentile(C,90), np.percentile(C,99))
