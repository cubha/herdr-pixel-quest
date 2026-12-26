# mk.py <season> <key: cyan|magenta> <r> <g> <b> : Gemini 반쪽 두 장 -> deco-<season>.png(996x732) + prev-<season>.png
import sys
from PIL import Image, ImageDraw, ImageFont
n, key = sys.argv[1], sys.argv[2]; mul = [float(x) for x in sys.argv[3:6]]
R = '/mnt/d/workspace/herdr-pixel-quest/mods/pixel-quest/'
def iskey(r, g, b): return (g - r > 70 and b - r > 70) if key == 'cyan' else (r - g > 70 and b - g > 70)
out = Image.new('RGBA', (498, 366), (0, 0, 0, 0))
for i, s in enumerate('LR'):
    im = Image.open(f's-{n}-{s}.png').convert('RGB'); W, H = im.size
    for y in range(140):
        for x in range(249):
            r, g, b = im.getpixel((int((x + .5) * W / 249), int((y + .5) * H / 140)))
            if iskey(r, g, b): continue
            if key == 'cyan' and min(g, b) - r > 10: g = b = r + 4  # 청록 번짐 제거
            if key == 'magenta' and min(r, b) - g > 12: r = b = g + 10
            out.putpixel((i * 249 + x, 19 + y if y < 70 else 366 - 140 + y), tuple(int(c * m) for c, m in zip((r, g, b), mul)) + (255,))
deco = out.resize((996, 732), Image.NEAREST); deco.save(f'deco-{n}.png')
bg = Image.open(R + ('art/look/tablet-astral-none.png' if sys.argv[6:]==['astral'] else 'art/look/tablet-%s-night.png' % (sys.argv[6] if len(sys.argv) > 6 else 'dark'))).convert('RGBA').resize((996, 732))
f = ImageFont.truetype('/mnt/d/kbridge/pq-live-backup-20261225/fonts/Galmuri11.ttf', 12); d = ImageDraw.Draw(bg)
lines = ['$ npm run test', '', '> pixel-quest@1.3.0 test', '> node --test tests/*.test.mjs', '', '✔ bounty pays glow bait (2.1ms)', '✔ fishing grades by rod and float (0.9ms)', '✔ camp opens from the status bar (1.4ms)', 'ℹ tests 189', 'ℹ pass 189', 'ℹ fail 0', '', '$ git status', 'On branch main', 'nothing to commit, working tree clean', '']
for k in range(34): d.text((14, 46 + k * 19), lines[k % len(lines)] + ('   src/roles/camp.js: 야영지 창을 다시 그립니다' if k % 5 == 3 else ''), font=f, fill=(206, 200, 184))
bg.alpha_composite(deco); bg.convert('RGB').save(f'prev-{n}.png')
