# cut.py <묶음+낚싯대…> : Gemini 결과를 칸으로 읽고, 모험가마다 낚싯대 없는 그림과 달라진 칸 중 처음 낚싯대 선분 둘레만 남긴다 -> rod/rod-<모험가>-<n>.png (rod-<모험가>.png와 같은 캔버스)
import sys, os, numpy as np
from PIL import Image
import rods_mk as mk
A=mk.A; os.makedirs('rod',exist_ok=True); os.makedirs('chk',exist_ok=True)
def cells(p):
    g=np.array(Image.open(p).convert('RGB')).astype(int); kx=g.shape[1]/210; ky=g.shape[0]/140; o=np.zeros((140,210,3),int)
    for y in range(140):
        for x in range(210):
            cy,cx=int((y+.5)*ky),int((x+.5)*kx); o[y,x]=np.median(g[cy-1:cy+2,cx-1:cx+2].reshape(-1,3),axis=0)
    return o
for j in sys.argv[1:]:
    g,r=j[0],int(j[1]); full=cells(f'out/s-{j}.png'); NR=np.array(Image.open(f'in/norod-{g}.png').convert('RGB')).astype(int)
    IN=np.array(mk.canvas(g,r).convert('RGB')).astype(int); same=(np.abs(full-IN).sum(2)<=40)
    print(j,'칸 일치(전체)',round(same.mean()*100,1),'%')
    row=[]
    for i,h in enumerate(mk.GROUPS[g]):
        if i==0: continue
        sx,sy=mk.slot(i); sit=Image.open(A+f'heroes/fishing/sit-{h}.png').convert('RGBA'); base=np.array(Image.open(A+f'heroes/fishing/rod-{h}.png').convert('RGBA'))
        Hh,Ww=base.shape[:2]; a=base[:,:,3]>0; ys,xs=np.where(a)
        ty=ys.min(); tx=xs[ys==ty].max(); by=ys.max(); bx=xs[ys==by].min()
        yy,xx=np.mgrid[0:Hh,0:Ww]; t=np.clip(((xx-bx)*(tx-bx)+(yy-by)*(ty-by))/((tx-bx)**2+(ty-by)**2),-0.02,1.0)
        d=np.hypot(xx-(bx+t*(tx-bx)),yy-(by+t*(ty-by))); zone=(d<=5)|((d<=8)&(t<0.35))|((np.hypot(xx-tx,yy-ty)<=6)&(yy>=ty-2))
        F=full[sy:sy+Hh,sx:sx+Ww]; N=NR[sy:sy+Hh,sx:sx+Ww]
        body=np.array(sit)[:,:,3]>0; df=np.abs(F-N).sum(2); k=((df>60)|((df>22)&(d<=2.5)&~body))&zone&(xx<=tx+1)   # 어두운 낚싯대(심연)는 남색 바탕과 차이가 작다: 선분 바로 둘레에서는 낮은 문턱
        # 모험가 몸 위(손·팔)는 낚싯대 쪽이 밝거나 아주 다를 때만: 다시 그려진 몸 칸이 끼지 않게
        k&=~body|(df>150)
        out=np.zeros((Hh,Ww,4),np.uint8); out[k,:3]=F[k]; out[k,3]=255
        Image.fromarray(out).save(f'rod/rod-{h}-{r}.png')
        hand=(same[sy:sy+Hh,sx:sx+Ww]|k)[body].mean()
        print(' ',h,'칸',int(k.sum()),'(처음',int(a.sum()),') 몸 칸 보존',round(hand*100,1),'%')
        c=Image.new('RGBA',(70,70),mk.NAVY); c.alpha_composite(sit); c.alpha_composite(Image.fromarray(out)); row.append(c)
    sh=Image.new('RGBA',(70*len(row),70),mk.NAVY)
    for i,c in enumerate(row): sh.paste(c,(i*70,0))
    sh.resize((sh.width*8,560),Image.NEAREST).save(f'chk/chk-{j}.png')
