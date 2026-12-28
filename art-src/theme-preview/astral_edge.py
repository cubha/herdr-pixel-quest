# astral_edge.py : 환생 결정 둘레의 검은 경계선을 어두운 청록으로 바꾼다(나무·바닥에는 검은 선이 없어서 결정만 굵은 도트처럼 보였다)
import sys
from PIL import Image
lum=lambda p:(p[0]*3+p[1]*6+p[2])/10
teal=lambda p:p[1]>120 and p[2]>120 and p[1]-p[0]>40
def fix(src,dst,k=0.42):
    im=Image.open(src).convert('RGBA').resize((498,366),Image.NEAREST); px=im.load(); n=0; ch=[]
    for y in range(290,366):
        for x in range(498):
            if lum(px[x,y])>=17: continue          # 밤하늘(밝기 18 안팎)보다 어두운 칸만 = 경계선
            nb=[px[u,v] for u in range(max(0,x-2),min(498,x+3)) for v in range(max(290,y-2),min(366,y+3)) if teal(px[u,v])]
            if len(nb)<2: continue
            ch.append((x,y,tuple(int(sum(p[i] for p in nb)/len(nb)*k) for i in range(3))+(255,)))
    for x,y,c in ch: px[x,y]=c
    im.resize((996,732),Image.NEAREST).save(dst); return len(ch)
if __name__=='__main__': print(fix(sys.argv[1],sys.argv[2],float(sys.argv[3]) if len(sys.argv)>3 else 0.42))
