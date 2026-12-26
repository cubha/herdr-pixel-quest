# astral_mk.py : 환생 3단계 = 기존 그림(하늘·은하·별길) 그대로 + 새로 다듬은 나무·바닥만 바꿔 끼우기
from PIL import Image
L='/mnt/d/workspace/herdr-pixel-quest/mods/pixel-quest/art/look/'
def cells(p): return Image.open(p).convert('RGB').resize((498,366),Image.NEAREST)
lum=lambda p:(p[0]*3+p[1]*6+p[2])/10
d3=cells(L+'deco-astral3-none-136.png'); d1=cells(L+'deco-astral1-none-136.png')
im=Image.open('s-a3b-R.png').convert('RGB'); W,H=im.size
N=[[im.getpixel((int((x+.5)*W/249),int((y+.5)*H/140))) for x in range(249)] for y in range(140)]   # N[y][x]
def gy(x):                                    # 새 그림에서 앞쪽 바닥이 시작하는 줄
    for y in range(104,139):
        if lum(N[y][x])>75 and lum(N[y+1][x])>60: return y
    return 139
G=[gy(x) for x in range(249)]
for x in range(220,234): G[x]=122   # 워터마크 자리: 바닥 높이를 양옆에서 잇는다
out=d3.copy()
for y in range(250,366):                      # 옛 나무 지우기: 1단계와 3단계 중 어두운 쪽 = 하늘
    for x in range(372,498):
        a,b=d3.getpixel((x,y)),d1.getpixel((x,y)); out.putpixel((x,y),a if lum(a)<lum(b) else b)
wm=lambda x,y:220<=x<234 and 108<=y<125
for y in range(140):
    for x in range(249):
        p=N[y][x]; X,Y=249+x,226+y
        if y>=G[x]:
            if wm(x,y): p=N[126+(y-G[x])%12][x]   # 같은 열의 아래쪽 바닥 질감을 빌린다
            out.putpixel((X,Y),p)             # 새 바닥
        elif not wm(x,y) and x>=123 and (lum(p)>=52 or sum(lum(N[j][i])>=90 for j in (y-1,y,y+1) for i in (x-1,x,x+1) if 0<=j<140 and 0<=i<249)>=3):
            out.putpixel((X,Y),p)             # 새 나무·결정(어두운 윤곽 포함)
for x in range(249):                          # 왼쪽 반 바닥: 새 바닥의 밋밋한 구간을 거울 타일로 잇기
    k=(248-x)%160; sx=22+(k if k<80 else 159-k)   # 결정이 없는 22~102열만 쓴다
    for y in range(G[sx],140): out.putpixel((x,226+y),N[y][sx])
out=out.resize((996,732),Image.NEAREST); out.save('deco-astral3-new.png'); out.save('/mnt/d/kbridge/audit/theme/z-astral2.png')
S='/tmp/claude-1001/s/458774642669/scratchpad/'
o=Image.new('RGB',(1200,780)); o.paste(d3.resize((996,732),Image.NEAREST).crop((596,472,996,732)).resize((1200,780),Image.NEAREST)); o.save(S+'a3-old.png')
out.crop((596,472,996,732)).resize((1200,780),Image.NEAREST).save(S+'a3-new.png')
out.crop((0,632,996,732)).resize((1992,200),Image.NEAREST).save(S+'a3-floor.png')
