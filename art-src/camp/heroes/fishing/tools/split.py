# 낚시 자세(낚싯대 듦)와 앉은 자세(낚싯대 없음)의 격자를 칸 단위로 대조해 낚싯대 조각을 뗀다.
# 조각 = 두 그림이 다른 칸 중 낚시 쪽이 배경이 아닌 칸. 앉은 자세 + 조각 = 낚시 자세여야 한다.
import sys; sys.path.insert(0,"/mnt/d/kbridge/camp-work-20261201b/tools")
import numpy as np
from PIL import Image
from shrink import fig
BG=np.array((16,20,36))
def one(n):
    f=np.asarray(Image.open(f"g-fish-{n}-full.png").convert("RGB")).astype(int)
    s=np.asarray(Image.open(f"g-sit-{n}-full.png").convert("RGB")).astype(int)
    d=np.abs(f-s).sum(2)>40; d[:,:56]=False; d[66:,118:]=False        # 오른쪽 아래 = 워터마크
    fbg=np.abs(f-BG).sum(2)<40
    piece=d&~fbg; erase=d&fbg                                          # erase: 앉은 쪽에만 있는 칸
    Image.fromarray(s[:,56:,:].astype(np.uint8)).crop((0,0,80,76)).save(f"_s.png"); sf=np.asarray(fig("_s.png"))
    # fig()가 자른 위치를 찾는다: 불투명 칸의 bbox
    sb=np.abs(s-BG).sum(2)>=40; sb[:,:56]=False; sb[66:,118:]=False
    lab=sb|piece; ys,xs=np.where(lab); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    H,W=y1-y0,x1-x0
    sit=np.zeros((H,W,4),np.uint8); rod=np.zeros((H,W,4),np.uint8)
    m=sb[y0:y1,x0:x1]; sit[m]=np.concatenate([s[y0:y1,x0:x1][m],np.full((m.sum(),1),255)],1)
    p=piece[y0:y1,x0:x1]; rod[p]=np.concatenate([f[y0:y1,x0:x1][p],np.full((p.sum(),1),255)],1)
    Image.fromarray(sit).save(f"pose/sit-{n}.png"); Image.fromarray(rod).save(f"pose/rod-{n}.png")
    print(n,"크기",W,H,"조각",piece.sum(),"지워야 할 칸",erase.sum(),"왼쪽 달라짐",(np.abs(f-s).sum(2)>40)[:,:56].sum())
    return sit,rod
import os; os.makedirs("pose",exist_ok=True)
rows=[]
for n in sys.argv[1:]:
    sit,rod=one(n)
    st=Image.open(f"/mnt/d/workspace/herdr-pixel-quest/art-src/camp/heroes/{n}.png").convert("RGBA")
    t=Image.new("RGBA",(190,80),(16,20,36,255)); S=Image.fromarray(sit); R=Image.fromarray(rod)
    t.alpha_composite(st,(24-st.width//2,74-st.height)); t.alpha_composite(S,(50,70-S.height))
    t.alpha_composite(S,(120,70-S.height)); t.alpha_composite(R,(120,70-S.height)); rows.append(t)
sh=Image.new("RGB",(190,80*len(rows)))
for i,t in enumerate(rows): sh.paste(t.convert("RGB"),(0,80*i))
sh.resize((sh.width*5,sh.height*5),Image.NEAREST).save("pose/sheet-"+"-".join(sys.argv[1:])[:40]+".png")
