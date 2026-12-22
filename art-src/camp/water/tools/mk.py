# 물가 장면 입력: 240x135칸 남색 바탕에 확정 모험가(앉음+낚싯대)와 슬라임을 놓고 8배로.
import sys
from PIL import Image
A='/mnt/d/workspace/herdr-pixel-quest/art-src/camp/'
W,H,K=240,135,8
bg=(16,20,40,255)
c=Image.new('RGBA',(W,H),bg)
n=sys.argv[1] if len(sys.argv)>1 else 'm3'
sit=Image.open(A+f'heroes/fishing/sit-{n}.png').convert('RGBA'); rod=Image.open(A+f'heroes/fishing/rod-{n}.png').convert('RGBA')
h=sit.copy(); h.alpha_composite(rod)
pet=Image.open(A+'pets/slime-2.png').convert('RGBA')
HX,HY=44,26          # 모험가 왼쪽 위
c.alpha_composite(h,(HX,HY))
pb=pet.getbbox(); pet=pet.crop(pb)
c.alpha_composite(pet,(HX-pet.width-4,HY+52-pet.height))
c.save(f'{sys.path[0]}/in-1x.png'); c.resize((W*K,H*K),Image.NEAREST).save(f'{sys.path[0]}/in.png')
print(h.size,pet.size)
