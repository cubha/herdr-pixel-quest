# comp.py : 구역이 주인공, 계절은 곁들임 -> c-<zone>-<season>.png (구역 장식 + 계절을 한 장으로)
#  위: 계절 매달림을 구역 테두리 두께만큼 내려 테두리 밑에 걸기(구역이 앞)
#  아래: 계절은 띠 높이까지만 구역 뒤에 깔고, 구역 윗면에 얇게 이어 얹는다(눈만 더미 위까지)
#  소품: 따로 받은 독립 소품(prop-<season>.png)을 구역 더미 왼쪽 바닥에 세운다
import sys
from PIL import Image
def cells(p): return Image.open(p).convert('RGBA').resize((498,366),Image.NEAREST)
lum=lambda p:(p[0]*3+p[1]*6+p[2])/10
def height(im,x,th=0,lim=70):
    a=im.getchannel('A')
    for y in range(366-lim,366):
        if a.getpixel((x,y))>th: return 366-y
    return 0
def height_lum(im,x):                         # 환생: 통짜 그림이라 밝기로 바닥 윗면을 찾는다
    for y in range(366-34,365):
        if lum(im.getpixel((x,y)))>75 and lum(im.getpixel((x,y+1)))>60: return 366-y
    return 6
def depth(im,x):
    a=im.getchannel('A'); d=0
    while d<40 and a.getpixel((x,19+d)): d+=1
    return d
SNOW={'winter','xmas'}
MINI={'spring':((1,2),(5,6,5)),'summer':((1,4),(5,6,5)),'autumn':((2,4),(5,6,5)),'halloween':((3,4),(5,5,5))}   # (바닥, 매달림)
def comp(z,s):
    zi=cells(f'z-{z}.png'); si=cells(f's-{s}.png'); full='astral' in z; th=220 if z=='throne' else 0
    hz=[height_lum(zi,x) if full else height(zi,x,th) for x in range(498)]; hs=[height(si,x) for x in range(498)]
    rim=1 if full else sorted(depth(zi,x) for x in range(498))[120]
    out=Image.new('RGBA',(498,366),(0,0,0,0)); top=si.crop((0,0,498,183))
    if not full: out.alpha_composite(top,(0,max(0,rim-1)))
    band=si.crop((0,366-8,498,366)); out.alpha_composite(band,(0,366-8))   # 계절 바닥은 띠 높이(8칸)까지만
    out.alpha_composite(zi)
    if full: out.alpha_composite(top,(0,2))
    floor=sorted(hz[100:400])[150]; heap=next((x for x in range(380,498) if hz[x]>floor+6),498)
    pr=Image.open(f'prop-{s}.png').convert('RGBA'); px=heap-pr.width+2 if heap<498 else 498-pr.width-4
    if full: px=300
    py=366-max(hz[px+pr.width//2],1)-pr.height+2
    out.alpha_composite(pr,(px,py))
    if s in MINI:                                                     # 그 계절임을 알려 주는 작은 소품: 글자가 덜 가는 오른쪽 반에만
        fl,hg=MINI[s]
        for k,x in zip(fl,(236,322)):
            m=Image.open(f'mini-{s}-{k}.png').convert('RGBA')
            if x+m.width<px-2 or full: out.alpha_composite(m,(x,366-max(hz[x+m.width//2],1)-m.height+2))
        for k,x in zip(hg,(262,350,436)):
            m=Image.open(f'mini-{s}-{k}.png').convert('RGBA'); out.alpha_composite(m,(x,19+(2 if full else rim-1)))
    plain=[x for x in range(30,240) if 3<=hs[x]<=8]; t=3 if s in SNOW else 4; sink=1 if s in SNOW else 2
    for x in range(498):
        if hz[x]==0 or full or (hz[x]>floor+4 and s not in SNOW): continue   # 환생은 결정·나무 둔덕을 건드리지 않는다
        sx=plain[x%len(plain)]
        out.alpha_composite(si.crop((sx,366-hs[sx],sx+1,366-hs[sx]+t)),(x,366-hz[x]-t+sink+1))
    out.resize((996,732),Image.NEAREST).save(f'c-{z}-{s}.png')
SS=['spring','summer','autumn','halloween','winter','xmas']
ZZ=['dark','crystal','ice','lava','moss','throne','throne2','astral','astral2']
if __name__=='__main__':
    for z in sys.argv[1:] or ZZ:
        for s in SS: comp(z,s)
