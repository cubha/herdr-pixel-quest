# 야영지 장면 전체(모험가·모닥불)에 펫 열세 종 x 세 단계를 얹어 [지금 | 새 명암]을 나열한다. RE 종은 relit/v3(이전 판)도 함께 보인다.
import base64, io, os, sys
from PIL import Image
P='/mnt/d/workspace/herdr-pixel-quest/art-src/camp/pets/'
OUT=sys.argv[1]; FINAL=len(sys.argv)>3 and sys.argv[3]=='final'; RE=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2] else []
N=[('slime','초록 슬라임'),('goldslime','황금 슬라임'),('mushroom','버섯'),('bat','박쥐'),('cat','고양이'),('ghost','유령'),('ember','불씨 정령'),('mimic','미믹'),('dragon','아기 용'),('owl','부엉이'),('rooster','수탉'),('crownkit','왕관 고양이'),('star','달 망토 정령')]
bg=Image.open('bg-1x.png').convert('RGBA')
def uri(f):
    p=Image.open(f).convert('RGBA'); t=bg.copy(); t.alpha_composite(p,(135-p.width//2,60-p.height)); t=t.resize((540,204),Image.NEAREST).convert('RGB')
    b=io.BytesIO(); t.save(b,'PNG',optimize=True); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
note=dict(l.rstrip('\n').split('\t') for l in open('notes5.tsv',encoding='utf-8')) if os.path.exists('notes5.tsv') else {}
h='''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>야영지 다음 단계</title>
<meta name="claude:search" content="픽셀아트 펫 열세 종을 세 단계씩 모닥불이 있는 던전 야영지 장면에 얹어, 원래 그림과 모닥불 빛 명암을 다시 입힌 그림을 나란히 비교하는 검토 페이지입니다. 어두운 바탕에 장면 그림이 세 칸씩 이어집니다.">
<style>
:root{color-scheme:dark;--bg:#12141b;--ink:#ece6d8;--mut:#a29b8c;--card:#1b1e28;--line:#2e3342;--acc:#f0a35c}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,"Noto Sans KR",sans-serif;overflow-x:clip}
main{max-width:1240px;margin:0 auto;padding:28px 16px;display:flex;flex-direction:column;gap:18px}
h1{font-size:34px;line-height:1.1;margin:0} h2{font-size:20px;margin:0 0 4px}
p{margin:0 0 6px}.mut{color:var(--mut);font-size:14px}
section{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px}
.g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}.g img{display:block;width:100%;image-rendering:pixelated;border-radius:4px}
.lab{font-size:14px;color:var(--mut);margin:10px 0 4px}.lab.new{color:var(--acc);font-weight:600}
.scroll{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:14px}.scroll a{color:var(--acc)}
@media(max-width:620px){.g{grid-template-columns:1fr}}
</style></head><body><main>
<h1>야영지 펫 열세 종, 모닥불 옆에 얹은 모습</h1>
<section><p>'+('색보정 최종본만 보입니다. 실제 야영지 장면(모험가·모닥불)의 불 오른쪽, 펫이 설 자리에 그대로 얹었습니다. 왼쪽부터 1, 2, 3단계입니다.' if FINAL else '실제 야영지 장면의 불 오른쪽에 얹어 지금과 새 명암을 나란히 둡니다. 왼쪽부터 1, 2, 3단계입니다.')+'</p>
<p class="mut">번호와 함께 "OK / 더 약하게 / 더 강하게"로 답해 주시면 그대로 확정합니다.</p>
<div class="scroll">'''+''.join(f'<a href="#{k}">{i}. {n}</a>' for i,(k,n) in enumerate(N,1))+'</div></section>'
for i,(k,n) in enumerate(N,1):
    src=lambda s: f'star/star-{s}.png' if k=='star' else P+f'{k}-{s}.png'
    R=[('최종','new',lambda s: f'relit/{k}-{s}.png')] if FINAL else [('지금','',src)]+([('이전 판 (지난번 페이지)','',lambda s: f'relit/v3/{k}-{s}.png')] if k in RE else [])+[('새 명암'+(' (이번에 다시 뽑음)' if k in RE else ''),'new',lambda s: f'relit/{k}-{s}.png')]
    h+=f'<section id="{k}"><h2>{i}. {n}</h2>'+(f'<p class="mut">{note[k]}</p>' if k in note and not FINAL else '')
    for tag,c,f in R:
        h+=f'<p class="lab {c}">{tag}</p><div class="g">'+''.join(f'<img alt="{n} {s}단계 {tag}" src="{uri(f(s))}">' for s in (1,2,3))+'</div>'
    h+='</section>'
h+='</main></body></html>'; open(OUT,'w',encoding='utf-8').write(h); print(len(h))
