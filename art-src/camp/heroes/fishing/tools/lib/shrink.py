# SD 시안 칸에서 모험가만 떼어 키 H칸으로 줄인다(Gemini에 줄 밑그림). 배경은 가장자리와 이어진 남색.
import sys, numpy as np
from PIL import Image
def fig(path):
    im=Image.open(path).convert("RGB"); a=np.asarray(im).astype(int)
    near=(a[...,2]>=24)&(a[...,0]<45)&(a[...,1]<50)&(a[...,2]<75)&(a[...,2]>a[...,0]+8)
    H,W=near.shape; bg=np.zeros((H,W),bool); st=[(y,x) for y in range(H) for x in (0,W-1)]+[(y,x) for x in range(W) for y in (0,H-1)]
    while st:
        y,x=st.pop()
        if 0<=y<H and 0<=x<W and near[y,x] and not bg[y,x]: bg[y,x]=True; st+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
    cols=np.where((~bg).sum(0)>3)[0]; rows=np.where((~bg).sum(1)>3)[0]
    # 옆 칸에서 넘어온 조각을 빼려고 가장 긴 이어진 열 구간만 쓴다
    runs=np.split(cols,np.where(np.diff(cols)>4)[0]+1); c=max(runs,key=len)
    box=(c[0],rows[0],c[-1]+1,rows[-1]+1); rgba=np.dstack([a,(~bg)*255]).astype("uint8")
    return Image.fromarray(rgba,"RGBA").crop(box)
if __name__=="__main__":
    Ht=int(sys.argv[1]); BG=(16,20,36); names=sys.argv[2:]
    out=Image.new("RGB",(len(names)*44,56),BG)
    for i,n in enumerate(names):
        f=fig(f"cells/{n}.concept.png"); w=round(f.width*Ht/f.height); s=f.resize((w,Ht),Image.BOX)
        t=Image.new("RGBA",(w,Ht),BG+(255,)); t.alpha_composite(s); out.paste(t.convert("RGB"),(i*44+(44-w)//2,54-Ht)); print(n,f.size,w)
    out.save(f"shrink{Ht}.png"); out.resize((out.width*8,out.height*8),Image.NEAREST).save(f"shrink{Ht}-x8.png")
