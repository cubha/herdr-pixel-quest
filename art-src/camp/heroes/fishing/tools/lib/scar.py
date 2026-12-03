# Gemini가 흉터만 더해 돌려준 그림에서 얼굴 피부 위에 달라진 칸만 떼어 확정본에 얹고, 열 명을 다시 모은다.
import os, numpy as np
from PIL import Image
BG=(16,20,36); CW,CH=48,72
out=Image.new("RGBA",(5*CW,2*CH),BG+(255,))
for r,s in enumerate("mf"):
    for i in range(1,6):
        n=f"{s}{i}"; f=Image.open(f"final/{n}.png").convert("RGBA")
        if os.path.exists(f"scar/g-{n}.png"):
            a=np.asarray(f).copy(); ox,oy=(48-f.width)//2,68-f.height
            g=np.asarray(Image.open(f"scar/g-{n}.png").convert("RGB")).astype(int)[oy:oy+f.height,ox:ox+f.width]
            o=a[...,:3].astype(int); d=np.abs(o-g).sum(2)
            skin=(o[...,0]>170)&(o[...,1]>100)&(o[...,0]>o[...,2]+45)&(a[...,3]>0)      # 피부·볼 칸만
            m=(d>45)&skin; m[40:]=False; m&=(g[...,0]>g[...,2]+25)&(g.sum(2)<o.sum(2))  # 더 어두운 붉은 갈색으로 바뀐 칸
            a[m,:3]=g[m]; f=Image.fromarray(a,"RGBA"); f.save(f"final/{n}.png"); print(n,"흉터 칸",int(m.sum()))
        out.alpha_composite(f,((i-1)*CW+(CW-f.width)//2,r*CH+CH-4-f.height))
out.convert("RGB").save("heroes64-1x.png"); out.convert("RGB").resize((5*CW*6,2*CH*6),Image.NEAREST).save("heroes64.png")
out.convert("RGB").crop((0,0,240,44)).resize((1920,352),Image.NEAREST).save("zoom-m.png"); out.convert("RGB").crop((0,72,240,116)).resize((1920,352),Image.NEAREST).save("zoom-f.png")
