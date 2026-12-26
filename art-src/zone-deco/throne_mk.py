# throne_mk.py : 왕좌 = 기존 그림을 입력으로 풍성하게 받은 뒤 격자에 맞춰 다시 그린 좌우 반쪽 -> z-throne2.png
#  Gemini가 위·아래를 한 장면으로 이어 그려서(커튼이 89줄까지) 93줄에서 나눈다
from PIL import Image
out=Image.new('RGBA',(498,366),(0,0,0,0)); M=0.86; NR=None
key=lambda p:p[1]-p[0]>70 and p[2]-p[0]>70
teal=lambda p:(p[1]-p[0]>25 and p[2]-p[0]>25 and abs(p[1]-p[2])<45) or p[1]-p[0]>15   # 청록·초록빛 번짐
for i,s in ((1,'R'),(0,'L')):
    im=Image.open(f's-th2-{s}.png').convert('RGB'); W,H=im.size
    N=[[im.getpixel((int((x+.5)*W/249),int((y+.5)*H/140))) for x in range(249)] for y in range(140)]
    if s=='R':
        NR=[r[:] for r in N]
        for y in range(112,125):                 # 워터마크(방석 위 옅은 별): 등받이는 위쪽, 앉는 면은 옆쪽 색을 빌린다
            for x in range(219,234): N[y][x]=NR[y-7][x] if y<=118 else (NR[y][445-x] if x>=224 else NR[y][x-8])
    else:
        for y in range(16):                      # 위쪽 주름 장식은 오른쪽 것을 거울로 이어 좌우 크기를 맞춘다
            for x in range(24,249): N[y][x]=NR[y][248-x]
    K=[[key(N[y][x]) for x in range(249)] for y in range(140)]
    for y in range(140):
        for x in range(249):
            p=N[y][x]
            if K[y][x]: continue
            if teal(p) and any(K[j][i] for j,i in ((y-1,x),(y+1,x),(y,x-1),(y,x+1)) if 0<=j<140 and 0<=i<249): continue   # 가장자리 청록 번짐만
            out.putpixel((i*249+x,19+y if y<93 else 226+y),tuple(int(c*M) for c in p)+(255,))
out=out.resize((996,732),Image.NEAREST); out.save('deco-throne-new.png'); out.save('/mnt/d/kbridge/audit/theme/z-throne2.png')
bg=Image.open('/mnt/d/kbridge/audit/theme/bg-throne-night.jpg').convert('RGBA'); bg.alpha_composite(out)
S='/tmp/claude-1001/s/458774642669/scratchpad/'
bg.convert('RGB').save(S+'th-full.png')
bg.crop((596,532,996,732)).resize((1200,600),Image.NEAREST).convert('RGB').save(S+'th-br.png')
bg.crop((0,532,400,732)).resize((1200,600),Image.NEAREST).convert('RGB').save(S+'th-bl.png')
bg.crop((696,30,996,230)).resize((900,600),Image.NEAREST).convert('RGB').save(S+'th-tr.png')
