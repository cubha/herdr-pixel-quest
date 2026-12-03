# Gemini 결과를 132×108칸으로 읽는다(칸 가운데 색의 중앙값). 색은 건드리지 않는다.
import sys, numpy as np
from PIL import Image
def read(src, C=132, R=108):
    a=np.asarray(Image.open(src).convert("RGB")).astype(int); bx,by=a.shape[1]/C,a.shape[0]/R
    g=np.zeros((R,C,3),"uint8")
    for y in range(R):
        for x in range(C):
            g[y,x]=np.median(a[int((y+.3)*by):int((y+.7)*by)+1,int((x+.3)*bx):int((x+.7)*bx)+1].reshape(-1,3),0)
    return Image.fromarray(g)
if __name__=="__main__": read(sys.argv[1]).save(sys.argv[2])
