# sheet.py <zone> : 여섯 계절의 아래 오른쪽·아래 왼쪽·위 오른쪽 3배 확대 시트
import sys; from PIL import Image
S='/tmp/claude-1001/s/458774642669/scratchpad/'; z=sys.argv[1]; SS=['spring','summer','autumn','halloween','winter','xmas']
def view(s,box):
    bg=Image.open('bg-astral.jpg' if 'astral' in z else f'bg-{z.replace("2","")}-night.jpg').convert('RGBA')
    bg.alpha_composite(Image.open(f'c-{z}-{s}.png').convert('RGBA')); c=bg.crop(box)
    return c.resize((c.width*3,c.height*3),Image.NEAREST).convert('RGB')
for name,box in (('br',(596,612,996,732)),('bl',(0,672,400,732)),('tr',(596,30,996,84))):
    h=(box[3]-box[1])*3; o=Image.new('RGB',(1200,h*6))
    for k,s in enumerate(SS): o.paste(view(s,box),(0,h*k))
    o.save(S+f'sh-{name}.png')
