# zgen.py : 구역 기본 장식 요청문 만들기 (p-z-<zone>-<L|R>.txt), 자리표시는 계절 것(in-spring=청록, in-summer=자홍)을 그대로 쓴다
Z = {
 'dark': ('magenta', 'an old stone dungeon',
  'a rough rim of dark grey dungeon stone along the very top edge with patches of deep green moss, a few thin dry roots and SHORT strands of hanging moss, and one or two tiny cobwebs',
  'a THIN layer of cracked dungeon stone covered with deep green moss, small pebbles, tiny ferns and a few tiny pale mushrooms',
  'a heap of mossy boulders and a broken stone block, with ferns, moss cushions and a few small pale mushrooms growing on it'),
 'crystal': ('cyan', 'a crystal cave',
  'a rough rim of dark violet cave rock along the very top edge with small purple amethyst crystal points growing downward, some with pale lilac tips',
  'a THIN ledge of dark violet cave rock with small purple and pink crystal shards and tiny glints',
  'a cluster of tall faceted amethyst crystals (purple, with pale lilac and pink faces and bright edges) growing from a dark rock base, with small crystals around it and a tiny miner pickaxe leaning on the rock'),
 'ice': ('magenta', 'a frozen ice cave',
  'a rim of frozen blue-grey rock along the very top edge with SHORT sharp icicles of clear pale-blue ice hanging down, each with a white highlight',
  'a THIN layer of smooth glacier ice and frost with small ice shards and tiny frozen pebbles',
  'a cluster of faceted pale-blue ice crystals and blocks of glacier ice on frozen rock, with deeper blue shadows and white edges'),
 'lava': ('cyan', 'a volcanic lava cave',
  'a rough rim of black basalt rock along the very top edge with SHORT stalactites, thin glowing orange cracks and a few small drips of lava',
  'a THIN crust of black basalt with glowing orange-red lava cracks and small molten puddles, a few dark stones',
  'a pile of jagged black basalt rocks of different sizes with glowing cracks, and a small lava fall pouring from the rocks into a glowing pool with a few embers right on it'),
 'moss': ('magenta', 'an overgrown mossy ruin',
  'a leafy rim of ivy and green vines along the very top edge with SHORT vine strands and small leaves hanging down, a few tiny white flowers',
  'a THIN layer of lush moss and short grass with clover, tiny red-capped mushrooms and small ferns',
  'an old mossy gravestone and a broken stone overgrown with ivy, ferns, a leafy bush and a group of red-capped mushrooms'),
 'throne': ('cyan', 'a royal treasure throne room',
  'a red velvet curtain valance along the very top edge with scalloped folds, a gold trim and SHORT gold tassels hanging down',
  'a THIN strip of dark red royal carpet with a gold border, scattered gold coins and a few tiny gems',
  'a golden throne with a dark red cushion standing at the very right, a small open treasure chest and a pile of gold coins with a crown, a goblet and a few red, blue and green gems in front of it'),
 'astral': ('magenta', 'a starlit astral realm in outer space',
  'a rim of deep navy-blue star rock along the very top edge with small pale-gold stars and teal crystal shards hanging down on thin threads',
  'a THIN layer of deep navy-blue star rock dusted with pale-gold star dust, with tiny teal glowing crystals',
  'a small glowing tree with a teal-white trunk and branches full of tiny gold and white lights like stars, standing on navy-blue rock with a few teal crystals around it (use only navy blue, teal, white and pale gold, no purple and no pink)'),
}
import sys
for z, (key, place, top, bot, heap) in Z.items():
    hexc = '#00ffff' if key == 'cyan' else '#ff00ff'
    for s in 'LR':
        t = f'''The attached picture is a rough placeholder for a transparent overlay that decorates the edges of a dark terminal window themed as {place}. Pure {key} ({hexc}) means "transparent, nothing here". The canvas is a grid of 249x140 square cells, each cell 6x6 screen pixels. Text is shown in the {key} area, so the decoration must stay SMALL and hug the edges exactly as far as the flat blue placeholder shapes do, not further.
Redraw the two flat blue placeholder shapes as beautiful, high-quality 16-bit pixel art (like a polished modern indie dungeon game), on the SAME grid (each cell 6x6 pixels, crisp squares, no blur, no anti-aliasing, no gradients), keeping their size and outline:
1. Top, replacing the blue band and its short spikes: {top}. The hanging parts are only as long as the placeholder spikes (3 to 8 cells{", and up to 16 cells only in the right corner where the placeholder has longer spikes" if s == "R" else ""}). Dark outlines, a few flat colours per object, small highlights.
2. Bottom, replacing the blue strip: {bot}. It is only as high as the placeholder (about 5 cells{" for most of the width" if s == "R" else ""}) and must reach the bottom edge and both side edges with no gap. {"In the right corner, exactly where the placeholder rises (about 30 cells high and 48 cells wide), put " + heap + ". Nothing else rises above the thin layer." if s == "R" else "Nothing rises above the thin layer."}
Everything else stays pure flat {key} {hexc} exactly, including the whole middle. Do not use {key} or any colour close to it inside the decoration. No background, no wall, no sky, no floating particles, no characters, no letters, no frame, no logo. NOT a photo, NOT 3D, NOT a painting.
IMPORTANT about pixel size: every single art pixel is exactly ONE grid cell (6x6 screen pixels). Do NOT draw chunky pixels that are 2 or 3 cells big. Objects are small and finely detailed: a single leaf, pebble or shard is only 2 to 4 cells, a mushroom or small crystal 4 to 8 cells, and the corner heap must NOT be taller than the blue placeholder mound (30 cells). Use muted, slightly dark colours that fit a dim dungeon, not bright saturated ones.
'''
        open(f'p-z-{z}-{s}.txt', 'w').write(t)
    print(z, key)
