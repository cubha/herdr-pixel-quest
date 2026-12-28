# astral5_mk.py <raw 폴더> <art/look 폴더(배포본)> <출력 폴더> [단계…]
# 환생(별의 성소) 다섯 단계 장면. 배포된 장면의 하늘·은하·별길은 그대로 두고 아래쪽만 바꾼다.
#  - 모래 들판: 다섯 단계가 같은 한 장을 쓴다. raw/s-g-L(왼쪽) → s-g-A(가운데) → s-g-C(오른쪽, 나무를 뺀 빈 들판)를 이어 붙인 498칸.
#  - 나무·결정·잔가지: 단계마다 raw/s-a<n>-R.png(오른쪽 아래 249x166칸)에서 덩어리째 떼어 새 들판 위에 세운다.
import sys
from PIL import Image
RAW, L, OUT = sys.argv[1:4]
CW, CH, Y0 = 249, 166, 200
lum = lambda p: (p[0]*3 + p[1]*6 + p[2]) / 10
BUCKETS = {85: 311, 115: 421, 136: 498, 170: 622, 210: 769}
WM = lambda x, y: 214 <= x < 236 and 131 <= y < 153            # Gemini 표식 자리

def cells(name):
    im = Image.open(f'{RAW}/{name}.png').convert('RGB'); w, h = im.size
    return [[im.getpixel((int((x+.5)*w/CW), int((y+.5)*h/CH))) for x in range(CW)] for y in range(CH)]

def tops(N, thr=42, win=0, w=CW):                               # 열마다 바닥이 시작하는 줄(결정·나무가 선 열은 이웃 맨바닥 높이)
    G = []
    for x in range(w):
        y = CH - 1
        while y > 100 and lum(N[y-1][x]) > thr: y -= 1
        G.append(y)
    if not win: return G
    return [sorted(G[max(0, x-win):x+win+1])[len(G[max(0, x-win):x+win+1])*17//20] for x in range(w)]   # 솟은 것(줄기·결정)은 무시

def ground():                                    # 498칸 들판 한 장: (칸, 바닥 시작 줄)
    P = {k: cells('s-g-' + k) for k in 'LAC'}; off = {'L': 0, 'A': 149, 'C': 249}
    T = {k: tops(P[k]) for k in P}
    for k in P:                                  # 표식 자리: 바닥 높이는 양옆을 잇고, 모래는 같은 열의 아래쪽 줄을 빌린다
        for x in range(214, 236):
            T[k][x] = round(T[k][211] + (T[k][238] - T[k][211]) * (x - 211) / 27)
            for y in range(T[k][x], 153): P[k][y][x] = P[k][153 + (y - T[k][x]) % 6][x]
    def cut(a, b, lo, hi):                       # 두 조각의 바닥 높이가 가장 잘 맞는 열에서 잇는다
        return min(range(lo, hi), key=lambda X: sum(abs(T[a][i-off[a]] - T[b][i-off[b]]) for i in range(X-3, X+4)))
    c1, c2 = cut('L', 'A', 160, 240), cut('A', 'C', 260, 380)
    M = [[None]*498 for _ in range(CH)]; G = []
    for X in range(498):
        k = 'L' if X < c1 else 'A' if X < c2 else 'C'; G.append(T[k][X-off[k]])
        for y in range(CH): M[y][X] = P[k][y][X-off[k]]
    return M, G

def parts(n):                                    # 단계 그림에서 나무·결정·잔가지 덩어리
    N = cells(f's-a{n}-R'); G0 = tops(N); P = tops(N, 42, 40)
    free = [x for x in range(CW) if G0[x] >= P[x] - 4 and not 214 <= x < 236]   # 아무것도 서 있지 않은 열
    G = []                                       # 앞 들판의 윗선: 무엇이 선 열은 양옆 맨바닥을 잇는다
    for x in range(CW):
        l = max([f for f in free if f <= x], default=None); r = min([f for f in free if f >= x], default=None)
        G.append(G0[x] if l == r else G0[r] if l is None else G0[l] if r is None else round(G0[l] + (G0[r] - G0[l]) * (x - l) / (r - l)))
    ink = lambda p: lum(p) >= 170 or (lum(p) >= 30 and p[1] - p[0] > 45) or (p[0] > 110 and p[0] > p[2] + 30)   # 능선 테두리(회청색)는 그림이 아니다
    flat = lambda x, y: lum(N[y][x]) < 90 and all(abs(lum(N[j][i]) - lum(N[y][x])) < 18 for j in (y-1, y, y+1) for i in (x-1, x, x+1) if 0 <= j < CH and 0 <= i < CW)   # 고른 면 = 빛무리
    art = lambda x, y: y < G[x] and not WM(x, y) and not flat(x, y) and (ink(N[y][x]) or sum(ink(N[j][i]) for j in (y-1, y, y+1) for i in (x-1, x, x+1) if 0 <= j < CH and 0 <= i < CW) >= 3)
    seen = set(); comps = []
    for y in range(CH):
        for x in range(CW):
            if (x, y) in seen or not art(x, y): continue
            st = [(x, y)]; seen.add((x, y)); c = []
            while st:
                a, b = st.pop(); c.append((a, b))
                for i in (a-1, a, a+1):
                    for j in (b-1, b, b+1):
                        if 0 <= i < CW and 0 <= j < CH and (i, j) not in seen and art(i, j): seen.add((i, j)); st.append((i, j))
            comps.append(c)
    return N, G, comps, {q for c in comps for q in c}

def build(n, b, M, GM, P):
    W = BUCKETS[b]; X0 = W - CW; N, G, comps, inked = P
    old = Image.open(f'{L}/deco-astral{n}-none-{b}.png').convert('RGB').resize((W, 366), Image.NEAREST)
    base = Image.open(f'{L}/deco-astral1-none-{b}.png').convert('RGB').resize((W, 366), Image.NEAREST)
    out = old.copy()
    src = lambda X: X - X0 + 249 if X - X0 + 249 >= 0 else (-(X - X0 + 249) - 1) % 249   # 들판 열: 좁으면 왼쪽을 덜 쓰고, 넓으면 거울로 잇는다
    grounded = [c for c in comps if any(y >= G[x] - 2 for x, y in c)]
    tree = max(grounded, key=len); low = max(y for x, y in tree)
    foot = sorted(x for x, y in tree if y >= low - 2); cx = foot[len(foot)//2]; tdy = GM[249 + cx] - G[cx]
    bx0 = max(0, min(x for c in grounded for x, y in c) - 6)            # 새 그림을 통째로 쓰는 구역: 왼쪽 끝
    by0 = max(0, min(y for x, y in tree) + min(tdy, 0) - 8)             #                          위쪽 끝
    def dy(x, y):                                 # 열마다 새 들판 높이에 맞춰 내리고 올린다. 나무(줄기 둘레와 가지 높이)는 한 덩어리로
        return tdy if abs(x - cx) <= 6 or y < GM[249 + x] - 16 else GM[249 + x] - G[x]
    def pick(x, y):                               # 새 그림의 그 칸(하늘·빛무리·나무·결정). 표식·바닥·뒤 능선이면 그 위쪽 하늘
        lit = lambda i, j: 0 <= i < CW and 0 <= j < CH and (lum(N[j][i]) >= 28 or N[j][i][1] - N[j][i][0] >= 12)
        # 그림이 아닌 밝은 칸 가운데 홀로 뜬 점(별)만 남긴다. 뒤 능선·둔덕·빛무리는 새 들판에 없으니 하늘로 돌린다
        ridge = lambda y: (x, y) not in inked and lit(x, y) and any(lit(x + a, y + b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b)
        if not (WM(x, y) or y >= G[x] or ridge(y)): return N[max(y, 0)][x]
        while y > 1 and (WM(x, y) or y >= G[x] or ridge(y) or (x, y) in inked or lum(N[y][x]) >= 28): y -= 2   # 그림·빛무리도 건너뛰어 맨하늘까지
        return N[max(y, 0)][x]
    stale = lambda o: lum(o) > 30 or o[1] - o[0] >= 10     # 옛 나무·빛무리·능선·결정(청록 기운 포함)
    for X in range(W):
        x = X - X0; gx = GM[src(X)]
        for y in range(by0 if x >= bx0 else 118, CH):
            if y >= gx: out.putpixel((X, Y0 + y), M[y][src(X)])                      # 새 들판
            elif x >= bx0:
                sy = y - dy(x, y); o = old.getpixel((X, Y0 + y))
                near = any((x + a, sy + b) in inked for a in (-1, 0, 1) for b in (-1, 0, 1))
                if near or stale(o):              # 새 그림이 놓이는 칸과 옛 그림이 있던 칸만 바꾼다(나머지 하늘은 배포본 그대로)
                    p = pick(x, sy); out.putpixel((X, Y0 + y), (14, 44, 58) if near and lum(p) < 13 else p)   # 검은 윤곽 → 어두운 청록
            elif stale(old.getpixel((X, Y0 + y))): out.putpixel((X, Y0 + y), old.getpixel((X, Y0 + y - 26)))   # 옛 능선·결정·잔가지 → 하늘
    for X in range(W):                            # 아래쪽 테두리 선(1단계에는 없다)은 배포본 그대로
        for Y in range(340, 366):
            if (X < 3 or X >= W - 3 or Y >= 363) and old.getpixel((X, Y)) != base.getpixel((X, Y)): out.putpixel((X, Y), old.getpixel((X, Y)))
    return out

if __name__ == '__main__':
    M, GM = ground(); assert len(GM) == 498 and all(120 < g < 160 for g in GM), (min(GM), max(GM))
    for n in [int(a) for a in sys.argv[4:]] or range(1, 6):
        P = parts(n)
        for b in BUCKETS:
            build(n, b, M, GM, P).resize((BUCKETS[b] * 2, 732), Image.NEAREST).save(f'{OUT}/deco-astral{n}-none-{b}.png', optimize=True)
        print('stage', n, 'ok')
