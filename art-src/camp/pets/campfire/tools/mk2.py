# 명암 다시 입히기 입력: 모험가·모닥불이 있는 장면을 왼쪽으로 당기고, 불 오른쪽에 펫 세 단계를 나란히 놓는다.
# 세 단계 폭의 합이 넓은 펫은 장면을 6칸 더 당기고 194칸째까지 쓴다(워터마크는 60행 아래라 겹치지 않는다).
import json, sys
from PIL import Image
k=sys.argv[1]; P='/mnt/d/workspace/herdr-pixel-quest/art-src/camp/pets/'; BG=(16,20,36)
src=lambda s: f'star/star-{s}.png' if k=='star' else P+f'{k}-{s}.png'
ps=[Image.open(src(s)).convert('RGBA') for s in (1,2,3)]; tot=sum(p.width for p in ps); wide=tot+4>99
S,lim=(42,195) if wide else (36,180)
bg=Image.open('bg-1x.png').convert('RGBA'); t=Image.new('RGBA',(200,80),BG+(255,))
t.paste(bg.crop((S,0,156,68)),(0,0)); x=156-S
while x<lim: t.paste(bg.crop((126,0,156,68)),(x,0)); x+=30
t.paste(BG+(255,),(lim,0,200,80))
x0=117-S; g=min(6,(lim-x0-tot)//2); x=x0; pos={}
for s,p in zip((1,2,3),ps): t.alpha_composite(p,(x,60-p.height)); pos[s]=(x,60-p.height,p.width,p.height); x+=p.width+g
assert x-g<=lim, (k,x)
json.dump(pos,open(f'in3/re-{k}.json','w')); print(k,wide,pos)
t.convert('RGB').resize((1600,640),Image.NEAREST).save(f'in3/re-{k}.png')
