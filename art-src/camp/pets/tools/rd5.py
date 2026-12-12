# 해상도 맞춘 판 읽기: out3/<k>.png(200x80칸, 그 자리 다시 칠하기) -> 칸 가운데 색으로 읽고 모험가 오른쪽 덩어리 셋을 pet3/<k>-1..3.png
import sys, numpy as np
from PIL import Image
src=open("rd.py").read(); exec(src[:src.index("k=sys.argv[1]")])
C,R=200,80
for k in sys.argv[1:]:
    im=np.asarray(Image.open(f"out3/{k}.png").convert("RGB")).astype(int); px=im.shape[1]/C; py=im.shape[0]/R
    g=np.zeros((R,C,3),int)
    for r in range(R):
        for c in range(C):
            q=im[int((r+.3)*py):int((r+.7)*py)+1,int((c+.3)*px):int((c+.7)*px)+1]; g[r,c]=np.median(q.reshape(-1,3),0)
    import os; x0=int(open(f'in3/{k}.x0').read()) if os.path.exists(f'in3/{k}.x0') else 45; g[64:]=BG; g[:,190:]=BG; g[:,:x0]=BG
    bg=flood(np.pad(np.abs(g-BG).sum(2)<24,1,constant_values=True),[(0,0)])[1:-1,1:-1]; mm=~bg
    cols=mm.any(0); runs=[]; x=0
    while x<C:
        if cols[x]:
            e=x
            while e<C and cols[e:e+3].any(): e+=1
            if mm[:,x:e].sum()>=40: runs.append((x,e))
            x=e
        else: x+=1
    out=[]
    for i,(a,b) in enumerate(runs,1):
        m=mm[:,a:b]; ys=np.where(m.any(1))[0]; y0,y1=ys.min(),ys.max()+1
        s=np.zeros((y1-y0,b-a,4),np.uint8); mk=m[y0:y1]; s[mk]=np.concatenate([g[y0:y1,a:b][mk],np.full((mk.sum(),1),255)],1)
        Image.fromarray(s).save(f"pet3/raw-{k}-{i}.png"); s,d,ad=outline(s); Image.fromarray(s).save(f"pet3/{k}-{i}.png"); out.append(s)
        o=Image.open(f"pet/crownkit-{i}.png"); print(k,i,"새",s.shape[1],"x",s.shape[0],"이전",o.size,"선 뺌",d,"더함",ad)
    h=Image.open("/mnt/d/kbridge/camp-work-20261202/knee/sit-m1.png").convert("RGBA"); h=h.crop(h.getbbox())
    old=[Image.open(f"pet/crownkit-{i}.png").convert("RGBA") for i in (1,2,3)]; new=[Image.fromarray(o) for o in out]
    W=h.width+sum(p.width+6 for p in old+new)+30; H=h.height+8; sh=Image.new("RGBA",(W,H),(16,20,36,255)); x=4
    for p in old: sh.alpha_composite(p,(x,H-4-p.height)); x+=p.width+6
    x+=8; sh.alpha_composite(h,(x,H-4-h.height)); x+=h.width+14
    for p in new: sh.alpha_composite(p,(x,H-4-p.height)); x+=p.width+6
    sh.convert("RGB").resize((W*7,H*7),Image.NEAREST).save(f"pet3/view-{k}.png")
