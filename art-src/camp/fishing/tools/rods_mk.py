# mk.py : 낚싯대 교체 요청 그림. 210x140칸(6배), 칸 70x70 여섯 자리. 첫 자리 = 남자 숙련 + 확정 새 낚싯대(기준), 나머지 = 바꿀 모험가 + 처음 낚싯대.
import sys, json
from PIL import Image
A='/mnt/d/workspace/herdr-pixel-quest/art-src/camp/'
NAVY=(22,24,46,255); K=6
GROUPS={'a':['m3','m1','m2','m4','m5','f1'],'b':['m3','f2','f3','f4','f5']}
def slot(i): return (i%3*70+1,i//3*70+2)
def canvas(g,rod,norod=False):
    c=Image.new('RGBA',(210,140),NAVY)
    for i,h in enumerate(GROUPS[g]):
        c.alpha_composite(Image.open(A+f'heroes/fishing/sit-{h}.png').convert('RGBA'),slot(i))
        if norod: continue
        f=A+(f'fishing/gear/rod-m3-{rod}.png' if i==0 else f'heroes/fishing/rod-{h}.png')
        c.alpha_composite(Image.open(f).convert('RGBA'),slot(i))
    return c
if __name__=='__main__':
    for g in GROUPS:
        canvas(g,0,True).save(f'in/norod-{g}.png')
        for r in (2,3,4): canvas(g,r).convert('RGB').resize((210*K,140*K),Image.NEAREST).save(f'in/in-{g}{r}.png')
