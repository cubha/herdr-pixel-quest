# comp.py : 구역이 주인공, 계절은 곁들임 -> c-<zone>-<season>.png (구역 장식 + 계절을 한 장으로)
#  위: 계절 매달림을 구역 테두리 두께만큼 내려 테두리 밑에 걸기(구역이 앞)
#  아래: 계절은 띠 높이까지만 구역 뒤에 깔고, 구역 윗면에 얇게 이어 얹는다(눈만 더미 위까지)
#  소품: 따로 받은 독립 소품(prop-<season>.png)을 구역 더미 왼쪽 바닥에 세운다
import sys
from PIL import Image
from float import floats
W=498
def fit(im):                                   # 창 폭 맞추기: 가운데 민자 구간(130~317칸)을 잘라 내거나 거울로 이어 붙여 늘린다
    g=W-498
    if g==0: return im
    out=Image.new('RGBA',(W,366),(0,0,0,0))
    if g<0:
        out.paste(im.crop((0,0,317+g,366)),(0,0)); out.paste(im.crop((317,0,498,366)),(317+g,0)); return out
    a=(g+1)//2; b=g-a
    out.paste(im.crop((0,0,317,366)),(0,0))
    out.paste(im.crop((317-a,0,317,366)).transpose(Image.FLIP_LEFT_RIGHT),(317,0))
    out.paste(im.crop((317-b,0,317,366)),(317+a,0))
    out.paste(im.crop((317,0,498,366)),(317+g,0)); return out
def cells(p):
    im=Image.open(p).convert('RGBA')
    if im.width==W*2 and W!=498: return im.resize((W,366),Image.NEAREST)   # 이미 그 폭으로 그려진 그림(환생)
    return fit(im.resize((498,366),Image.NEAREST))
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
ZSRC={}                                        # 구역 그림을 다른 파일에서 읽을 때(look_mk의 환생 단계)
MINI={'spring':((1,2),(5,6,5)),'summer':((1,4),(5,6,5)),'autumn':((2,4),(5,6,5)),'halloween':((3,4),(5,5,5))}   # (바닥, 매달림)
def drop(im,pts):
    for q in pts: im.putpixel(q,(0,0,0,0))
def dark_blobs(im):                            # 계절 그림에 원래 있던 검은 박쥐·거미(어두운 바탕에서 얼룩으로 보인다)
    px=im.load(); seen=set(); res=[]
    dk=lambda x,y: px[x,y][3] and lum(px[x,y])<52
    for y0 in range(19,90):
        for x0 in range(W):
            if (x0,y0) in seen or not dk(x0,y0): continue
            st=[(x0,y0)]; seen.add((x0,y0)); c=[]
            while st:
                x,y=st.pop(); c.append((x,y))
                for u,v in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                    if 0<=u<W and 19<=v<90 and (u,v) not in seen and dk(u,v): seen.add((u,v)); st.append((u,v))
            if len(c)>=12: res.append(c)
    return res
def comp(z,s,dst=None):
    d=W-498
    zi=cells(ZSRC.get(z,f'z-{z}.png')); si=cells(f's-{s}.png'); full='astral' in z; th=220 if z=='throne' else 0
    hz=[height_lum(zi,x) if full else height(zi,x,th) for x in range(W)]; hs=[height(si,x) for x in range(W)]
    rim=1 if full else sorted(depth(zi,x) for x in range(W))[W//4]
    floor=sorted(hz[100:W-98])[(W-198)//2]; thin=floor<=4 and not full          # 왕좌: 바닥이 금선뿐이라 계절 띠가 그대로 드러난다
    out=Image.new('RGBA',(W,366),(0,0,0,0)); top=si.crop((0,0,W,183))
    if s=='halloween':
        for b in dark_blobs(top): drop(top,b)
    pad=Image.new('RGBA',(W,366),(0,0,0,0)); pad.alpha_composite(top)
    for f in floats(pad): drop(top,f)                                    # 테두리와 떨어져 떠 있는 낱 조각
    if full and s=='halloween': top=Image.merge('RGBA',[ch.point(lambda v:min(255,int(v*1.5+18))) for ch in top.split()[:3]]+[top.getchannel('A')])   # 밤하늘에 묻혀서 밝힌다
    if not full: out.alpha_composite(top,(0,max(0,rim-1)))
    bh=5 if thin else 8
    band=si.crop((0,366-bh,W,366))
    if not thin: out.alpha_composite(band,(0,366-bh))                   # 계절 바닥은 띠 높이까지만 구역 뒤에
    out.alpha_composite(zi)
    if thin:                                                            # 왕좌는 띠를 얇게, 평평한 바닥에서만 금선 앞에 깐다
        for x in range(W):
            if hz[x]<=floor+2: out.alpha_composite(band.crop((x,0,x+1,bh)),(x,366-bh))
    if full: out.alpha_composite(top,(0,2))
    if not full:
        for f in floats(out):
            if max(q[1] for q in f)<183: drop(out,f)
    heap=next((x for x in range(380+d,W) if hz[x]>floor+6),W)
    pr=Image.open(f'prop-{s}.png').convert('RGBA'); px=heap-pr.width+2 if heap<W else W-pr.width-4
    if full: px=min(range(max(4,230+d),340+d),key=lambda x:(max(hz[x:x+pr.width])-min(hz[x:x+pr.width]),abs(x-300-d)))   # 수정 무리를 피해 가장 고른 모래 위에
    py=366-max(sorted(hz[px:px+pr.width])[pr.width//4] if full else hz[px+pr.width//2],1)-pr.height+2   # 환생: 수정 꼭대기가 아니라 모래 높이에
    out.alpha_composite(pr,(px,py))
    if s in MINI:                                                     # 그 계절임을 알려 주는 작은 소품: 글자가 덜 가는 오른쪽 반에만
        fl,hg=MINI[s]
        for k,x in zip(fl,(236+d,322+d)):
            if x<8: continue
            m=Image.open(f'mini-{s}-{k}.png').convert('RGBA')
            if full: x=min(range(max(8,x-34),x+35),key=lambda u:(not(u+m.width<px-2 or u>px+pr.width+2),max(hz[u:u+m.width])-min(hz[u:u+m.width]),abs(u-x)))   # 수정 위에 얹히지 않게
            if x+m.width<px-2 or x>px+pr.width+2: out.alpha_composite(m,(x,366-max(sorted(hz[x:x+m.width])[m.width//4] if full else hz[x+m.width//2],1)-m.height+2))
        for k,x in zip(hg,(262+d,350+d,436+d)):
            if x<8: continue
            m=Image.open(f'mini-{s}-{k}.png').convert('RGBA'); tops=[i for i in range(m.width) if m.getpixel((i,0))[3]]
            out.alpha_composite(m,(x,19+(2 if full else max(1,min(depth(zi,x+i) for i in tops)-2))))   # 꼭지가 테두리에 2칸 물리게
    plain=[x for x in range(30,130) if 3<=hs[x]<=8]; t=3 if s in SNOW else 4; sink=1 if s in SNOW else 2
    for x in range(W):
        if hz[x]==0 or full or thin and hz[x]<=floor+2: continue      # 환생은 결정·나무 둔덕을 건드리지 않는다
        onheap=hz[x]>floor+4
        if onheap and s not in SNOW: continue
        if onheap and hz[x]>max(hz[max(0,x-3)],hz[min(W-1,x+3)])+6: continue   # 가는 기둥 꼭대기에는 눈을 얹지 않는다
        sx=plain[x%len(plain)]                                        # 바닥과 더미 위 눈은 같은 두께·같은 깊이(층이 이어지게; 사용자가 확정한 모양)
        out.alpha_composite(si.crop((sx,366-hs[sx],sx+1,366-hs[sx]+t)),(x,366-hz[x]-t+sink+1))
    if not full:                                                      # 어디에도 붙지 않고 떠 있는 부스러기는 걷는다
        for f in floats(out):
            if len(f)<=14: drop(out,f)
            else: print('  float',z,s,min(f),len(f))
    if dst: return out
    out.resize((996,732),Image.NEAREST).save(f'c-{z}-{s}.png')
SS=['spring','summer','autumn','halloween','winter','xmas']
ZZ=['dark','crystal','ice','lava','moss','throne','throne2','astral','astral2']
if __name__=='__main__':
    for z in sys.argv[1:] or ZZ:
        for s in SS: comp(z,s)
