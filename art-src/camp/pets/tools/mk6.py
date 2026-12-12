# 기준 펫 입력(200x80칸, 8배): 왼쪽 = 사용자가 확정한 펫 둘(수준 기준), 오른쪽 = 고칠 펫 세 단계. 경계 열은 in3/<k>.x0 에 적는다.
import sys
from PIL import Image
C,R,K=200,80,8; BG=(16,20,36); G=62
A={"slime":("ghost-2","mushroom-2"),"goldslime":("ghost-2","mushroom-2"),"cat":("rooster-3","ember-1"),"crownkit":("rooster-3","ember-1")}
for k in sys.argv[1:]:
    t=Image.new("RGBA",(C,R),BG+(255,)); x=4
    for a in A[k]:
        p=Image.open(f"ok/{a}.png").convert("RGBA"); t.alpha_composite(p,(x,G-p.height)); x+=p.width+5
    x+=5; open(f"in3/{k}.x0","w").write(str(x-3))
    for s in (1,2,3):
        p=Image.open(f"pet/{k}-{s}.png").convert("RGBA"); t.alpha_composite(p,(x,G-p.height)); x+=p.width+5
    assert x<=C-8,(k,x)
    t.convert("RGB").resize((C*K,R*K),Image.NEAREST).save(f"in3/{k}.png"); print(k,x)
