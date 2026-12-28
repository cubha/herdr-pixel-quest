# astral5b_mk.py <raw 폴더> <astral5_mk 출력 폴더> <출력 폴더> [단계…]
# 둘째 손질(raw/s-e1·s-e2 = 왼쪽 들판에 흩을 작은 수정이 그려진 들판 두 조각): astral5_mk가 만든 장면의 오른쪽 아래 249x166칸을 Gemini가 다시 그린 raw/s-b<n>.png
# (나무 밑동의 뿌리·모래 둔덕, 새 수정 무리)에서 바닥과 그 위에 선 것만 가져온다. 하늘은 그대로 둔다.
import sys
from PIL import Image
RAW, SRC, OUT = sys.argv[1:4]
CW, CH, Y0, KEEP = 249, 166, 200, 4                              # KEEP: 왼쪽 끝 열은 들판과 이어지게 그대로
BUCKETS = {85: 311, 115: 421, 136: 498, 170: 622, 210: 769}
lum = lambda p: (p[0]*3 + p[1]*6 + p[2]) / 10
WM = lambda x, y: 216 <= x < 234 and 133 <= y < 152              # Gemini 표식 자리
teal = lambda p: p[1] - p[0] > 45
ink = lambda p: lum(p) >= 170 or (lum(p) >= 30 and p[1] - p[0] > 45) or (p[0] > 110 and p[0] > p[2] + 30)

def art(N):                                                       # 그림 칸: 밝거나 청록·금빛이거나, 그런 칸에 둘러싸인 칸
    I = [[ink(N[y][x]) for x in range(CW)] for y in range(CH)]
    near = lambda x, y: sum(I[j][i] for j in (y-1, y, y+1) for i in (x-1, x, x+1) if 0 <= j < CH and 0 <= i < CW)
    return [[I[y][x] or near(x, y) >= 3 for x in range(CW)] for y in range(CH)]

def rd(name):
    im = Image.open(f'{RAW}/{name}.png').convert('RGB'); w, h = im.size
    return [[im.getpixel((int((x+.5)*w/CW), int((y+.5)*h/CH))) for x in range(CW)] for y in range(CH)]

def scatter():                                                    # 왼쪽 들판에 흩을 작은 수정: [(오른쪽 끝에서 잰 열, 줄, 색)…] 묶음들
    res = []
    for k, off in (('e1', 498), ('e2', 747)):                     # raw/s-e1: 오른쪽 끝에서 498~249칸, s-e2: 747~498칸
        T = rd('s-' + k); A = art(T); seen = set()
        G = [next(y for y in range(60, CH) if all(lum(T[j][x]) > 42 for j in range(y, min(y + 6, CH)))) for x in range(CW)]
        for y in range(CH):
            for x in range(CW):
                if (x, y) in seen or not A[y][x] or WM(x, y): continue
                st = [(x, y)]; seen.add((x, y)); c = []
                while st:
                    a, b = st.pop(); c.append((a, b))
                    for i in (a-1, a, a+1):
                        for j in (b-1, b, b+1):
                            if 0 <= i < CW and 0 <= j < CH and (i, j) not in seen and A[j][i] and not WM(i, j): seen.add((i, j)); st.append((i, j))
                top = min(q[1] for q in c); low = max(q[1] for q in c); gl = min(G[q[0]] for q in c)
                if len(c) < 4 or not any(teal(T[b][a]) for a, b in c) or low < gl - 2 or top < gl - 12: continue   # 별·높이 솟은 것은 뺀다
                cells = {(a, b): T[b][a] for a, b in c}
                for a in {q[0] for q in c}:                       # 밑에 쌓인 모래 두 줄도 같이
                    m = max(b for i, b in c if i == a)
                    for b in (m + 1, m + 2):
                        if b < CH - 4: cells[(a, b)] = T[b][a]
                res.append((min(q[0] for q in c) - off, [(a - off, b, v) for (a, b), v in cells.items()]))
    return [c for _, c in sorted(res, key=lambda r: -r[0])]
SC = scatter(); SHARE = {1: 2, 2: 6, 3: 10, 4: 15, 5: 20}           # 단계마다 스무 묶음 가운데 몇 묶음을 놓는가
print('scatter', len(SC))

for n in [int(a) for a in sys.argv[4:]] or range(1, 6):
    T = rd(f's-d{n}')
    G = []                                                        # 열마다 바닥(과 그 위에 선 것)이 시작하는 줄
    for x in range(CW):
        y = CH - 1
        while y > 60 and lum(T[y-1][x]) > 42: y -= 1
        G.append(y)
    side = sorted(G[204:216] + G[234:246]); G[216:234] = [side[len(side)*3//4]] * 18   # 표식 열: 표식이 하늘에 찍히면 바닥으로 읽히니 양옆 모래 높이로
    assert all(g > 60 for g in G[:KEEP]) and min(G) >= 60, n
    AT = art(T)
    for b, W in BUCKETS.items():
        src = Image.open(f'{SRC}/deco-astral{n}-none-{b}.png').convert('RGB').resize((W, 366), Image.NEAREST)
        out = src.copy(); X0 = W - CW
        AI = art([[src.getpixel((X0 + x, Y0 + y)) for x in range(CW)] for y in range(CH)])
        for x in range(KEEP, CW):
            for y in range(CH):
                if Y0 + y >= 363: continue                       # 맨 아래 테두리 선은 그대로
                c = src.getpixel((X0 + x, Y0 + y))
                if WM(x, y):                                      # 표식 자리: 뿌리(청록)만 가져오고, 옛 조각은 위쪽 하늘로
                    if teal(T[y][x]) or (y >= G[x] - 1 and lum(c) < 60): out.putpixel((X0 + x, Y0 + y), T[y][x])
                    elif y < G[x] - 1 and c[1] - c[0] >= 8 and lum(c) < 60: out.putpixel((X0 + x, Y0 + y), T[y][min(248, 467 - x)])   # 옅은 띠 → 오른쪽 옆 하늘
                    elif AI[y][x] and lum(c) < 100 or teal(c): out.putpixel((X0 + x, Y0 + y), src.getpixel((X0 + x, Y0 + y - 30)))
                elif y >= G[x] - 1 or AT[y][x] or AI[y][x] or (c[1] - c[0] >= 8 and lum(c) < 60):   # 마지막: 줄기 옆에 남은 옅은 띠
                    out.putpixel((X0 + x, Y0 + y), T[y][x])
        for i, c in enumerate(SC):
            if (i * 7 + 3) % 20 < SHARE[n]:
                for a, r, v in c:
                    if W + a >= 0 and Y0 + r < 363: out.putpixel((W + a, Y0 + r), v)
        out.resize((W * 2, 732), Image.NEAREST).save(f'{OUT}/deco-astral{n}-none-{b}.png', optimize=True)
    print('stage', n, 'ok')
