import base64, io
from PIL import Image
W='/mnt/d/kbridge/camp-water-20261222/'; A='/mnt/d/workspace/herdr-pixel-quest/mods/pixel-quest/art/'
def uri(im):
    b=io.BytesIO(); im.save(b,'PNG'); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
scene=Image.open('scene-norod.png').convert('RGB'); piece=Image.open(W+'float-piece.png').convert('RGBA')
bob=piece.crop((127,88,137,95)); bub=Image.open(A+'say-tall.png').convert('RGBA'); bang=Image.open(A+'bang-big.png').convert('RGBA')
water=Image.open('zoom-bg.png').convert('RGB').crop((0,30,240,125)); bob=Image.open('zoom-float.png').convert('RGBA').crop((0,30,240,125))
import json,os
def rodc(f):   # 낚싯대 조각(59x63)을 장면 캔버스의 제자리(63,25)에 놓는다
    c=Image.new('RGBA',(240,135)); c.alpha_composite(Image.open(f).convert('RGBA'),(63,25)); return uri(c)
FP=[uri(piece)]+[uri(Image.open(f'float-{n}.png')) for n in(2,3,4)]
RP=[rodc('/mnt/d/workspace/herdr-pixel-quest/art-src/camp/heroes/fishing/rod-m3.png')]+[rodc(f'rod-m3-{n}.png') for n in(2,3,4)]
ZB=[uri(Image.open(f).convert('RGBA').crop((0,30,240,125))) for f in('zoom-float.png','zoom-float-feather.png','zoom-float-crystal.png','zoom-float-star.png')]
FI=[uri(Image.open(f'fish/f{i:02d}.png')) for i in range(1,13)]
I={k:uri(v) for k,v in dict(scene=scene,piece=piece,bob=bob,bub=bub,bang=bang,water=water).items()}
html='''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>낚시 입질 구상</title>
<meta name="claude:search" content="도트 야영지 물가에서 하는 낚시 미니게임의 구상 시안. 찌가 떨리고 느낌표가 뜨면 눌러서 확대 창을 열고, 움직이는 눈금이 초록 구간에 올 때 당겨 물고기를 낚는다. 직접 눌러 볼 수 있는 어두운 동굴 물색 화면과 설계 메모가 함께 있다.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&family=IBM+Plex+Mono:wght@500&display=swap">
<style>
:root{ /* 배치: 위에 눌러 보는 장면, 아래에 흐름 네 단계와 설계 메모. 동굴 물색 한 가지 테마 */
  --bg:#0f1622; --panel:#172132; --line:#2a3850; --text:#e6ebf3; --mute:#94a3ba; --accent:#e9b44c; --good:#5cc98b; --bad:#ec6a5e;
  --body:"IBM Plex Sans KR",system-ui,sans-serif; --mono:"IBM Plex Mono",ui-monospace,monospace; color-scheme:dark }
*{box-sizing:border-box} html,body{margin:0}
body{background:var(--bg);color:var(--text);font:400 16px/1.65 var(--body);padding:28px 16px 64px}
main{max-width:980px;margin:0 auto;display:grid;gap:36px}
h1{font-size:28px;line-height:1.25;margin:0 0 6px;text-wrap:balance} h2{font-size:20px;margin:0}
p{margin:0;max-width:66ch} .lead{color:var(--mute)} section{display:grid;gap:14px}
img{image-rendering:pixelated;display:block}
.scene{position:relative;container-type:inline-size;border:1px solid var(--line);border-radius:6px;overflow:hidden;aspect-ratio:240/135;user-select:none;background:#0b111b}
.scene>*{--u:calc(100cqw/240)}
.scene .full{position:absolute;inset:0;width:100%;height:100%}
#piece{transition:none}
#piece.bite{animation:shake .18s linear infinite alternate}
#piece.sunk{transform:translateY(calc(var(--u)*3))}
@keyframes shake{from{transform:translateX(calc(var(--u)*-1))}to{transform:translateX(calc(var(--u)*1))}}
#hit{position:absolute;left:calc(var(--u)*118);top:calc(var(--u)*46);width:calc(var(--u)*34);height:calc(var(--u)*56);background:none;border:0;padding:0;cursor:default}
#hit.on{cursor:pointer}
#hit:focus-visible,.btn:focus-visible,#win:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
#bub{position:absolute;left:calc(var(--u)*136);top:calc(var(--u)*50);width:calc(var(--u)*28);height:calc(var(--u)*36);display:none;pointer-events:none;animation:blink .5s linear infinite alternate}
#bub.on{display:block} #bub img{position:absolute}
#bub .b{inset:0;width:100%;height:100%} #bub .m{left:calc(var(--u)*15);top:calc(var(--u)*8);width:calc(var(--u)*4);height:calc(var(--u)*20)}
@keyframes blink{from{opacity:.55}to{opacity:1}}
#msg{position:absolute;left:0;right:0;bottom:calc(var(--u)*4);text-align:center;font:500 clamp(12px,calc(var(--u)*6),22px)/1.3 var(--body);color:var(--text);text-shadow:0 1px 0 #000,0 0 6px #000;pointer-events:none}
#win{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:calc(var(--u)*150);background:var(--panel);border:calc(var(--u)*1) solid var(--accent);border-radius:calc(var(--u)*2);padding:calc(var(--u)*5);display:none;gap:calc(var(--u)*4);cursor:pointer;box-shadow:0 0 0 100cqw rgba(5,8,14,.62)}
#win.on{display:grid}
#win h3{margin:0;font:700 clamp(11px,calc(var(--u)*6.5),24px)/1.2 var(--body);display:flex;justify-content:space-between;gap:8px}
#win h3 span{font:500 clamp(10px,calc(var(--u)*5),18px)/1.4 var(--mono);color:var(--mute)}
.pond{position:relative;aspect-ratio:240/95;border-radius:calc(var(--u)*1.5);overflow:hidden;border:1px solid var(--line)}
.pond .w{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
#big{position:absolute;inset:0;width:100%;height:100%;animation:bobble .7s ease-in-out infinite alternate}
#big.tug{animation:tug .12s linear infinite alternate}
@keyframes bobble{from{transform:translateY(0)}to{transform:translateY(calc(var(--u)*2))}}
@keyframes tug{from{transform:translate(calc(var(--u)*-1.5),calc(var(--u)*5))}to{transform:translate(calc(var(--u)*1.5),calc(var(--u)*7))}}
.tag{position:absolute;right:calc(var(--u)*2);top:calc(var(--u)*2);font:500 clamp(9px,calc(var(--u)*4),13px)/1 var(--body);color:var(--mute);background:rgba(10,15,24,.75);padding:3px 6px;border-radius:99px}
.bar{position:relative;height:calc(var(--u)*9);background:#0b111b;border:1px solid var(--line);border-radius:99px;overflow:hidden}
#zone{position:absolute;top:0;bottom:0;background:var(--good);opacity:.8}
#mark{position:absolute;top:-2px;bottom:-2px;width:calc(var(--u)*2);margin-left:calc(var(--u)*-1);background:var(--text);border-radius:2px}
.row{display:flex;justify-content:space-between;align-items:center;gap:8px;font:500 clamp(10px,calc(var(--u)*5),17px)/1.3 var(--body);color:var(--mute)}
.pips{display:flex;gap:calc(var(--u)*2)} .pips i{width:calc(var(--u)*5);height:calc(var(--u)*5);border-radius:50%;border:1px solid var(--mute)} .pips i.ok{background:var(--good);border-color:var(--good)} .pips i.no{background:var(--bad);border-color:var(--bad)}
#card{display:none;text-align:center;gap:calc(var(--u)*3)} #card.on{display:grid}
#card img{margin:0 auto;height:calc(var(--u)*34);image-rendering:pixelated}
.dex{display:grid;gap:10px;grid-template-columns:repeat(auto-fill,minmax(190px,1fr))}
.fc{background:#0b1020;border:1px solid var(--line);border-radius:6px;padding:12px;display:grid;gap:4px;justify-items:center;text-align:center}
.fc img{height:66px;image-rendering:pixelated} .fc b{font-size:15px} .fc em{font-style:normal;font-size:13px} .fc span{color:var(--mute);font-size:13px;line-height:1.5}
.g0{color:#d8d2c0}.g1{color:#7fd08a}.g2{color:#6ab0ff}.g3{color:#ffc94a}
#card b{font-size:clamp(12px,calc(var(--u)*7),24px)} #card em{font-style:normal;color:var(--accent);font-size:clamp(10px,calc(var(--u)*5),16px)}
.ctl{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.btn{font:500 14px/1 var(--body);color:var(--text);background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:10px 14px;cursor:pointer}
.btn:hover{border-color:var(--accent)} .ctl small{color:var(--mute)} .ctl label{display:flex;gap:8px;align-items:center;color:var(--mute);font-size:14px} h3{margin:8px 0 0;font:600 15px/1.3 var(--body)}
.steps{display:grid;gap:10px;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));counter-reset:s}
.step{background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:14px 16px;display:grid;gap:4px;align-content:start;counter-increment:s}
.step b::before{content:counter(s) ". ";color:var(--accent);font-family:var(--mono)} .step span{color:var(--mute);font-size:14px;line-height:1.55}
.tw{overflow-x:auto;border:1px solid var(--line);border-radius:6px}
table{border-collapse:collapse;width:100%;min-width:600px;font-size:14.5px}
th,td{padding:10px 12px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top} tr:last-child td{border-bottom:0}
th{background:var(--panel);color:var(--mute);font-weight:500;font-size:13px} td.n{font:500 14px/1.6 var(--mono);white-space:nowrap}
ul{margin:0;padding-left:20px;max-width:66ch} li{margin:4px 0}
@media (prefers-reduced-motion:reduce){#piece.bite,#bub,#big,#big.tug{animation:none}}
</style></head><body><main>
<header><h1>낚시 입질 구상</h1>
<p class="lead">찌가 떨리며 느낌표가 뜨고, 누르면 확대 창이 열려 물고기와 줄다리기를 합니다. 아래 장면을 직접 눌러 볼 수 있습니다.</p></header>

<section>
<div class="scene" id="scene">
  <img class="full" src="__scene__" alt="동굴 물가 턱에 앉아 낚싯대를 든 모험가">
  <img class="full" id="rodp" alt="">
  <img class="full" id="piece" src="__piece__" alt="">
  <div id="bub"><img class="b" src="__bub__" alt=""><img class="m" src="__bang__" alt=""></div>
  <button id="hit" type="button" aria-label="찌 누르기"></button>
  <div id="msg" aria-live="polite"></div>
  <div id="win" tabindex="0" role="group" aria-label="낚시 확대 창">
    <h3><b id="wt">물렸다!</b><span id="wtime"></span></h3>
    <div id="play" style="display:grid;gap:inherit">
      <div class="pond"><img class="w" src="__water__" alt=""><img id="big" src="__bob__" alt="크게 보이는 찌"></div>
      <div class="bar"><div id="zone"></div><div id="mark"></div></div>
      <div class="row"><span>눈금이 초록에 올 때 누르기</span><span class="pips" id="pips"></span></div>
    </div>
    <div id="card"><img id="fimg" alt=""><b id="fname"></b><em id="frare"></em><span class="row" style="justify-content:center" id="fnote"></span></div>
  </div>
</div>
<div class="ctl"><button class="btn" id="now" type="button">바로 입질 오게 하기</button><button class="btn" id="again" type="button">다시 던지기</button><small>스페이스 키로도 누를 수 있습니다.</small></div>
<div class="ctl"><label>낚싯대 <select class="btn" id="rod"></select></label><label>찌 <select class="btn" id="flt"></select></label><small id="gear" aria-live="polite"></small></div>
</section>

<section><h2>흐름</h2>
<div class="steps">
<div class="step"><b>기다림</b><span>찌가 물 위에 떠 있습니다. 몇 초 사이 아무 때나 입질이 옵니다. 좋은 찌일수록 빨리 옵니다.</span></div>
<div class="step"><b>입질</b><span>찌가 좌우로 떨리고 느낌표 말풍선이 깜박입니다. 찌에 따라 2.5~3.5초 안에 찌를 누릅니다. 늦으면 물고기가 달아납니다.</span></div>
<div class="step"><b>줄다리기</b><span>확대 창이 열리고 찌가 물속으로 끌려갑니다. 좌우로 오가는 눈금이 초록 구간에 올 때 누릅니다. 등급에 따라 두 번에서 네 번 맞히면 낚고, 낚싯대가 버티는 횟수를 넘겨 빗나가면 줄이 끊어집니다.</span></div>
<div class="step"><b>결과</b><span>낚은 물고기가 창에 나오고 도감에 올라갑니다. 맞힐 때마다 눈금이 빨라지고, 귀한 물고기일수록 초록 구간이 좁습니다.</span></div>
</div></section>

<section><h2>장비와 등급 계획</h2>
<p class="lead">장비마다 맡는 일을 하나씩 나눴습니다. 찌는 무엇이 무는지를, 낚싯대는 문 것을 끌어올리는 힘을, 미끼는 한 번의 운을 맡습니다. 위 장면에서 낚싯대와 찌를 바꾸면 낚시터의 그림과 난이도가 함께 바뀌고, 확대 창의 큰 찌도 고른 찌로 바뀝니다.</p>
<h3>물고기 등급</h3>
<div class="tw"><table>
<tr><th>등급</th><th>초록 구간 폭</th><th>눈금 왕복 시간</th><th>맞힐 횟수</th><th>어종 수 (1단계)</th></tr>
<tr><td>흔함</td><td class="n">30%</td><td class="n">1.6초</td><td class="n">2번</td><td class="n">5종</td></tr>
<tr><td>드묾</td><td class="n">22%</td><td class="n">1.3초</td><td class="n">3번</td><td class="n">4종</td></tr>
<tr><td>희귀</td><td class="n">16%</td><td class="n">1.1초</td><td class="n">3번</td><td class="n">2종</td></tr>
<tr><td>전설</td><td class="n">12%</td><td class="n">0.95초</td><td class="n">4번</td><td class="n">1종</td></tr>
</table></div>
<h3>낚싯대 (끌어올리는 힘)</h3>
<div class="tw"><table>
<tr><th>낚싯대</th><th>값</th><th>초록 구간</th><th>빗나가도 되는 횟수</th></tr>
<tr><td>낡은 낚싯대</td><td class="n">처음부터 있음</td><td class="n">그대로</td><td class="n">1번 (2번째에 끊김)</td></tr>
<tr><td>참나무 낚싯대</td><td class="n">500 G + 흔함 물고기 10마리</td><td class="n">1.15배</td><td class="n">1번</td></tr>
<tr><td>강철 낚싯대</td><td class="n">1,500 G + 드묾 물고기 10마리</td><td class="n">1.3배</td><td class="n">2번</td></tr>
<tr><td>심연 낚싯대</td><td class="n">3,000 G + 희귀 물고기 8마리</td><td class="n">1.5배</td><td class="n">2번</td></tr>
</table></div>
<h3>찌 (무엇이 무는가)</h3>
<div class="tw"><table>
<tr><th>찌</th><th>값</th><th>흔함 / 드묾 / 희귀 / 전설</th><th>입질에 누를 시간</th><th>기다림</th></tr>
<tr><td>코르크 찌</td><td class="n">처음부터 있음</td><td class="n">60 / 27 / 10 / 3%</td><td class="n">2.5초</td><td class="n">3~7초</td></tr>
<tr><td>깃털 찌</td><td class="n">300 G + 흔함 물고기 6마리</td><td class="n">52 / 31 / 13 / 4%</td><td class="n">3초</td><td class="n">3~6초</td></tr>
<tr><td>수정 찌</td><td class="n">900 G + 드묾 물고기 6마리</td><td class="n">44 / 34 / 17 / 5%</td><td class="n">3초</td><td class="n">2~5초</td></tr>
<tr><td>별빛 찌</td><td class="n">2,000 G + 희귀 물고기 5마리</td><td class="n">36 / 36 / 21 / 7%</td><td class="n">3.5초</td><td class="n">2~5초</td></tr>
</table></div>
<h3>미끼 (한 번의 운)</h3>
<ul>
<li>미끼는 골드로 팔지 않습니다. 현상금 게시판과 던전에서 얻는 소모품입니다.</li>
<li>빛 미끼: 입질 한 번에 하나를 쓰고, 그 입질의 희귀·전설 확률이 두 배가 됩니다.</li>
<li>미끼 없이도 낚시는 됩니다.</li>
</ul>
</section>

<section><h2>낚을 확률 (계산값)</h2>
<p class="lead">누르는 시각이 목표에서 평균 0.04초쯤 흔들리는 사람을 가정해 계산했습니다. 사람 손으로 잰 값이 아닙니다.</p>
<div class="tw"><table>
<tr><th>낚싯대</th><th>흔함</th><th>드묾</th><th>희귀</th><th>전설</th></tr>
<tr><td>낡은 낚싯대</td><td class="n">100%</td><td class="n">91%</td><td class="n">56%</td><td class="n">10%</td></tr>
<tr><td>참나무 낚싯대</td><td class="n">100%</td><td class="n">96%</td><td class="n">67%</td><td class="n">16%</td></tr>
<tr><td>강철 낚싯대</td><td class="n">100%</td><td class="n">100%</td><td class="n">91%</td><td class="n">40%</td></tr>
<tr><td>심연 낚싯대</td><td class="n">100%</td><td class="n">100%</td><td class="n">96%</td><td class="n">52%</td></tr>
</table></div>
<div class="tw"><table>
<tr><th>장비 조합</th><th>든 골드 (누적)</th><th>전설 한 마리까지 던지는 횟수 (평균)</th></tr>
<tr><td>낡은 낚싯대 + 코르크 찌</td><td class="n">0 G</td><td class="n">약 330번</td></tr>
<tr><td>참나무 낚싯대 + 깃털 찌</td><td class="n">800 G</td><td class="n">약 160번</td></tr>
<tr><td>강철 낚싯대 + 수정 찌</td><td class="n">3,200 G</td><td class="n">약 50번</td></tr>
<tr><td>심연 낚싯대 + 별빛 찌</td><td class="n">8,200 G</td><td class="n">약 27번</td></tr>
</table></div>
<ul>
<li>한 번 던지는 데 10~15초쯤 걸립니다. 처음 장비로 전설은 한 시간 넘게 걸리고, 끝 장비로는 6분쯤입니다.</li>
<li>손이 느린 사람(흔들림 0.06초)은 처음 장비로 희귀 26%, 전설 3%입니다. 낚싯대가 이 차이를 메웁니다.</li>

<li>물고기는 팔 수 없습니다. 도감, 펫 먹이, 던전 음식으로만 씁니다. 그래서 낚시가 골드를 벌어 주지 않습니다.</li>
</ul></section>

<section><h2>물고기 열두 종 (1단계, 던전 물가)</h2>
<p class="lead">그림은 28칸 전리품보다 큰 약 50×30칸입니다. 낚았을 때 확대 창과 도감에 나옵니다. 못 낚은 어종은 도감에서 검은 실루엣으로 보입니다.</p>
<div class="dex" id="dex"></div>
<ul>
<li>한 등급 안에서는 어종이 같은 확률로 나옵니다. 흔함 5종, 드묾 4종, 희귀 2종, 전설 1종입니다.</li>
<li>등급 색은 흔함 회백, 드묾 초록, 희귀 파랑, 전설 금입니다. 전리품과 같은 색에 드묾(초록)만 더했습니다.</li>
<li>낚은 물고기는 마릿수로 쌓입니다. 장비 값으로 치르고, 뒤 단계에서 펫 먹이와 던전 음식으로 씁니다. 전설은 쓰이지 않고 도감에만 남습니다.</li>
</ul></section>

<section><h2>낚싯대와 찌의 값</h2>
<p class="lead">값은 골드와 물고기를 함께 냅니다. 구역 장비가 골드와 그 구역 전리품을 함께 받는 것과 같은 방식입니다. 골드는 퀘스트를 해서, 물고기는 낚시를 해서 모읍니다.</p>
<div class="tw"><table>
<tr><th>단계</th><th>낚싯대</th><th>찌</th><th>이 단계 골드</th><th>골드 모으는 날 (하루 퀘스트 10개 가정)</th><th>물고기 모으는 시간 (계산값)</th></tr>
<tr><td>1</td><td>낡은 낚싯대 · 기본</td><td>코르크 찌 · 기본</td><td class="n">0 G</td><td class="n">-</td><td class="n">-</td></tr>
<tr><td>2</td><td>참나무 · 500 G + 흔함 10</td><td>깃털 · 300 G + 흔함 6</td><td class="n">800 G</td><td class="n">4일</td><td class="n">흔함 16마리, 약 6분</td></tr>
<tr><td>3</td><td>강철 · 1,500 G + 드묾 10</td><td>수정 · 900 G + 드묾 6</td><td class="n">2,400 G</td><td class="n">12일</td><td class="n">드묾 16마리, 약 12분</td></tr>
<tr><td>4</td><td>심연 · 3,000 G + 희귀 8</td><td>별빛 · 2,000 G + 희귀 5</td><td class="n">5,000 G</td><td class="n">25일</td><td class="n">희귀 13마리, 약 18분</td></tr>
</table></div>
<ul>
<li><b>값의 기준</b>: 단계마다 약 세 배, 두 배로 오릅니다. 찌는 같은 단계 낚싯대의 60~65%입니다. 낚싯대가 낚을 확률을 더 크게 올리기 때문입니다.</li>
<li><b>다른 물건과의 자리</b>: 심연 낚싯대 3,000 G는 왕좌 갑옷(3,000 G), 수정 광산(3,000 G)과 같고 새끼 용(5,000 G)보다 쌉니다. 전체 8,200 G는 퀘스트 410개 분량이고, 구역 장비 전체(22,500 G)의 3분의 1 남짓입니다.</li>
<li><b>순서</b>: 앞 단계를 가져야 다음 단계를 살 수 있습니다. 낚싯대와 찌는 서로 따로 올립니다.</li>
<li><b>사는 방법</b>: 펫·장비와 같습니다. 누르면 바로 사고, 되팔 수 없고, 모자라면 무엇이 얼마나 모자란지 알려 줍니다. 산 것은 바로 끼워지고, 가진 것 중에서 바꿔 낄 수 있습니다.</li>
<li><b>파는 곳</b>: 지금 상점 창에 "낚시" 탭을 하나 더합니다.</li>
<li><b>물고기 값이 하는 일</b>: 골드만 많은 사람이 첫날 끝 장비를 사 버리는 것을 막습니다. 희귀 물고기는 강철 낚싯대쯤 있어야 잘 낚이므로 단계를 차례로 밟게 됩니다.</li>
</ul>
<p class="lead">하루 퀘스트 10개(200 G)는 가정입니다. 실제 하루 수입은 재지 않았습니다. 이미 모아 둔 골드가 있으면 그만큼 빨라집니다.</p></section>

<section><h2>모드에서 만드는 방법</h2>
<ul>
<li><b>찌 떨림과 느낌표</b>: 펫의 입력 대기 표시와 같은 방식입니다. 찌 조각의 좌우 위치를 0.18초 주기로 되풀이하고, 말풍선과 느낌표는 펫 그림을 그대로 씁니다.</li>
<li><b>확대 창</b>: 캐릭터 창처럼 겹쳐 뜨는 창입니다. 찌는 위아래 위치만 되풀이합니다.</li>
<li><b>눈금</b>: 좌우 위치 되풀이로 움직이고, 맞았는지는 누른 시각에서 눈금 위치를 계산해 판정합니다.</li>
<li><b>확대 창 그림</b>: 동굴 수면 배경과 큰 찌를 따로 받아 두 겹으로 얹었습니다. 찌만 움직입니다.</li>
<li><b>새로 필요한 그림</b>: 물고기 실루엣 열두 장, 나머지 모험가 아홉 명의 낚싯대 조각. 입질 물 튐 그림은 쓰지 않습니다.</li>
</ul>
<p class="lead">확인이 필요한 것: 모드의 위치 되풀이가 일정한 속도로 오가는지입니다. 그렇지 않으면 화면의 눈금과 계산한 위치가 어긋납니다.</p></section>
</main>
<script>
const $=i=>document.getElementById(i);
const FISH=[["동굴 피라미","흔함",2,.30,1600],["등불 붕어","드묾",3,.22,1300],["수정 메기","희귀",3,.16,1100],["심연 잉어","전설",4,.12,950]]; // 이름, 등급, 맞힐 횟수, 폭, 왕복 ms
const RODS=[["낡은 낚싯대",1,2],["참나무 낚싯대",1.15,2],["강철 낚싯대",1.3,3],["심연 낚싯대",1.5,3]];             // 이름, 폭 배수, 끊기는 빗나감 수
const FLTS=[["코르크 찌",[.60,.27,.10,.03],2500,3000,7000],["깃털 찌",[.52,.31,.13,.04],3000,3000,6000],["수정 찌",[.44,.34,.17,.05],3000,2000,5000],["별빛 찌",[.36,.36,.21,.07],3500,2000,5000]]; // 이름, 등급 확률, 누를 시간, 기다림
const SP=[["동굴 피라미",0,"어디서나 무는 은빛 잔챙이."],["눈먼 동굴어",0,"빛을 본 적이 없어 눈이 없다."],["이끼 붕어",0,"등에 이끼를 기르는 느긋한 붕어."],["돌 미꾸라지",0,"돌 틈에 숨어 지낸다."],["창백 가재",0,"물고기는 아니지만 미끼를 문다."],
["등불 붕어",1,"배가 등불처럼 빛난다."],["뼈 물고기",1,"죽은 뒤에도 헤엄치는 것을 잊지 못했다."],["횃불 송어",1,"옆구리의 반점이 불씨처럼 깜박인다."],["유리 뱀장어",1,"속이 비쳐 물속에서는 보이지 않는다."],
["수정 메기",2,"등에 자수정이 자란다. 광부들이 탐낸다."],["유령 잉어",2,"잡았다고 생각하면 손을 빠져나간다."],["심연 용잉어",3,"호수 바닥의 주인. 본 사람이 드물다."]]; // 이름, 등급, 설명
const FI=__FI__,GR=["흔함","드묾","희귀","전설"];
const rod=()=>RODS[$("rod").value],flt=()=>FLTS[$("flt").value];
const S={st:"idle",t:0,timer:0,fish:null,hits:0,miss:0,zone:0,period:0,t0:0};
function pick(){let r=Math.random();const o=flt()[1];let g=0;for(let i=0;i<4;i++){if((r-=o[i])<0){g=i;break}}const c=SP.map((x,i)=>i).filter(i=>SP[i][1]===g);S.sp=c[Math.floor(Math.random()*c.length)];return FISH[g]}
function tri(x){x=x%1;return x<.5?x*2:2-x*2}                       // 0→1→0, 일정한 속도
function pos(now){return tri((now-S.t0)/S.period)}                 // 누른 시각만으로 눈금 위치 계산
function clr(){clearTimeout(S.timer)}
function cast(){clr();S.st="wait";$("piece").className="full";$("bub").className="";$("hit").className="";$("win").className="";$("msg").textContent="입질을 기다리는 중…";S.timer=setTimeout(bite,flt()[3]+Math.random()*(flt()[4]-flt()[3]))}
function bite(){clr();S.st="bite";$("piece").className="full bite";$("bub").className="on";$("hit").className="on";$("msg").textContent="찌를 누르세요!";S.timer=setTimeout(()=>end("달아났다. 너무 늦었습니다."),flt()[2])}
function end(text){clr();S.st="over";$("piece").className="full";$("bub").className="";$("hit").className="";$("win").className="";$("msg").textContent=text;S.timer=setTimeout(cast,2200)}
function open(){clr();S.st="reel";S.fish=pick();S.hits=0;S.miss=0;S.period=S.fish[4];S.w=Math.min(.6,S.fish[3]*rod()[1]);$("piece").className="full sunk";$("bub").className="";$("hit").className="";$("msg").textContent="";
  $("play").style.display="grid";$("card").className="";$("wt").textContent="물렸다! 당겨라";$("big").className="tug";$("win").className="on";$("win").focus({preventScroll:true});round()}
function round(){S.zone=.08+Math.random()*(.84-S.w);S.t0=Date.now();$("zone").style.left=S.zone*100+"%";$("zone").style.width=S.w*100+"%";pips()}
function pips(){let h="";for(let i=0;i<S.fish[2];i++)h+='<i class="'+(i<S.hits?"ok":"")+'"></i>';h+='<span style="width:6px"></span>';for(let i=0;i<rod()[2];i++)h+='<i class="'+(i<S.miss?"no":"")+'"></i>';$("pips").innerHTML=h}
function pull(){if(S.st!=="reel")return;const p=pos(Date.now());
  if(p>=S.zone&&p<=S.zone+S.w){S.hits++;S.period*=.85}else S.miss++;
  if(S.hits>=S.fish[2]){pips();S.st="card";$("play").style.display="none";$("card").className="on";$("wt").textContent="낚았다!";$("wtime").textContent="";$("fname").textContent=SP[S.sp][0];$("frare").textContent=S.fish[1];$("frare").className="g"+SP[S.sp][1];$("fimg").src=FI[S.sp];$("fnote").textContent="도감에 올라갑니다. 창을 누르면 다시 던집니다.";return}
  if(S.miss>=rod()[2]){end("줄이 끊어졌다.");return}
  round()}
function frame(){if(S.st==="reel"){$("mark").style.left=pos(Date.now())*100+"%"}requestAnimationFrame(frame)}
$("hit").addEventListener("click",()=>{if(S.st==="bite")open()});
$("win").addEventListener("click",()=>{if(S.st==="reel")pull();else if(S.st==="card")cast()});
$("now").addEventListener("click",()=>{if(S.st==="wait")bite()});
$("again").addEventListener("click",cast);
addEventListener("keydown",e=>{if(e.code!=="Space"&&e.key!=="Enter")return;if(e.target.closest&&e.target.closest(".ctl"))return;
  if(S.st==="bite"){e.preventDefault();open()}else if(S.st==="reel"){e.preventDefault();pull()}else if(S.st==="card"){e.preventDefault();cast()}});
console.assert(tri(0)===0&&tri(.25)===.5&&tri(.5)===1&&tri(.75)===.5,"tri");
const FP=__FP__,RP=__RP__,ZB=__ZB__;
function gear(){$("rodp").src=RP[$("rod").value]||RP[0];$("piece").src=FP[$("flt").value]||FP[0];$("big").src=ZB[$("flt").value]||ZB[0];const o=flt()[1];$("gear").textContent="초록 구간 "+rod()[1]+"배 · 빗나감 "+(rod()[2]-1)+"번까지 · 희귀 "+Math.round(o[2]*100)+"% · 전설 "+Math.round(o[3]*100)+"%"}
RODS.forEach((r,i)=>$("rod").add(new Option(r[0],i)));FLTS.forEach((f,i)=>$("flt").add(new Option(f[0],i)));
$("rod").addEventListener("change",gear);$("flt").addEventListener("change",()=>{gear();if(S.st==="wait")cast()});
console.assert(FLTS.every(f=>Math.abs(f[1].reduce((a,b)=>a+b)-1)<1e-9),"odds");
$("dex").innerHTML=SP.map((x,i)=>'<div class="fc"><img src="'+FI[i]+'" alt=""><b>'+x[0]+'</b><em class="g'+x[1]+'">'+GR[x[1]]+'</em><span>'+x[2]+'</span></div>').join("");
console.assert(SP.length===12&&FI.length===12&&[5,4,2,1].every((n,g)=>SP.filter(x=>x[1]===g).length===n),"species");
gear();cast();frame();
</script></body></html>'''
for k,v in I.items(): html=html.replace('__'+k+'__',v)
html=html.replace('__FP__',json.dumps(FP)).replace('__RP__',json.dumps(RP)).replace('__FI__',json.dumps(FI)).replace('__ZB__',json.dumps(ZB))
open('index.html','w',encoding='utf8').write(html); print(len(html), '__' in html.split('<script>')[0].replace('__',''))
