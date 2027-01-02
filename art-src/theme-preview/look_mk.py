# look_mk.py : 합성 결과를 모드 장식 그림으로 -> deco-<구역>-<계절>-<폭>.png (창 폭 다섯 가지, 높이 732)
#   python3 look_mk.py <모드 art/look 폴더> [구역 ...]
import sys
from PIL import Image
import comp
ZONE={'dark':'dark','light':'dark','crystal':'crystal','ice':'ice','lava':'lava','moss':'moss','throne':'throne2'}
BUCKETS=[85,115,136,170,210]                  # look.js BUCKETS (폭/높이 x 100)
out=sys.argv[1]
def shade(im):                                 # 밝은 테마: 흰 눈이 밝은 석판에 묻혀서 눈만 푸른 회색으로 낮춘다
    px=im.load()
    for y in range(im.height):
        for x in range(im.width):
            r,g,b,a=px[x,y]
            if a and min(r,g,b)>105 and max(r,g,b)-min(r,g,b)<70: px[x,y]=(int(r*.58),int(g*.66),int(b*.84),a)
    return im
for b in BUCKETS:
    comp.W=int(round(732*b/100/2))               # 칸 수 = 폭 px / 2
    for key in [k for k in sys.argv[2:] if k in ZONE] or ([] if sys.argv[2:] else ZONE):
        z=ZONE[key]
        for s in ['none']+comp.SS:
            im=comp.cells(f'z-{z}.png') if s=='none' else comp.comp(z,s,True)
            if key=='light' and s in comp.SNOW: im=shade(im)
            im=im.resize((comp.W*2,732),Image.NEAREST)
            im.save(f'{out}/deco-{key}-{s}-{b}.png',optimize=True)
    for n in range(1,6):                       # 별의 성소: 배포된 단계별 통짜 그림 위에 계절 매달림과 소품만 얹는다
        comp.ZSRC[f'astral{n}']=f'{out}/deco-sanctum{n}-none-{b}.png'
        for s in comp.SS: comp.comp(f'astral{n}',s,True).convert('RGB').resize((comp.W*2,732),Image.NEAREST).save(f'{out}/deco-sanctum{n}-{s}-{b}.png',optimize=True)
    print(b,comp.W*2)
