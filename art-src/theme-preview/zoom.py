# zoom.py out.png k  zone:season:x0:y0:x1:y1 ...  (칸 좌표) -> 바탕 위 k배 확대를 세로로 쌓기
import sys; from PIL import Image
S='/tmp/claude-1001/s/458774642669/scratchpad/'; k=int(sys.argv[2]); rows=[]
for a in sys.argv[3:]:
    z,s,x0,y0,x1,y1=a.split(':'); b=[int(v)*2 for v in (x0,y0,x1,y1)]
    bg=Image.open('bg-astral.jpg' if 'astral' in z else f'bg-{z.replace("2","")}-night.jpg').convert('RGBA').resize((996,732))
    bg.alpha_composite(Image.open(f'c-{z}-{s}.png' if s else f'z-{z}.png').convert('RGBA')); c=bg.crop(b)
    rows.append(c.resize((c.width*k//2,c.height*k//2),Image.NEAREST).convert('RGB'))
o=Image.new('RGB',(max(r.width for r in rows),sum(r.height+6 for r in rows)),(255,0,255)); y=0
for r in rows: o.paste(r,(0,y)); y+=r.height+6
o.save(S+sys.argv[1])
