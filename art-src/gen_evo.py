"""The redrawn pet lines (mods/pixel-quest/art) and the pictures the pet tab's stage view asks for.
  python3 art-src/gen_evo.py
Nothing is drawn here. art-src/evo/<key>-<stage>-<a|s>.png are Gemini's edits of the old
sprites (limbs and baby mushrooms; claws and fangs; a crown, then a cape; the dragon's
eggshell, horns, then spikes and fire: all three of its stages), read on their 2 px grid.
They are copied under names of their own (Herdr keeps a picture by its path):
  pet2-<key>-<stage>-<a|s>[-r].png      the bar's pet, both ways
  pet2-<key>-1-s-x.png                  stage 1 crouched, all black (a pet not owned yet)
For every pet and stage, up:
  <name>-x2.png                         twice the size (the stage view's picture)
  <name>-q2.png                         the same, one flat color (a stage not reached yet)
"""
import os, glob
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(os.path.dirname(HERE), 'mods', 'pixel-quest', 'art')
SHADE = (62, 80, 120)
def put(im, name): im.save(os.path.join(ART, name), optimize=True)
def x2(im): return im.resize((im.width * 2, im.height * 2), Image.NEAREST)
def flat(im):
    a = np.asarray(im.convert('RGBA')).copy(); a[..., :3] = SHADE; a[..., 3] = np.where(a[..., 3] > 0, 255, 0)
    return Image.fromarray(a)
sizes = {}
for f in sorted(glob.glob(os.path.join(HERE, 'evo', '*.png'))):
    key, stage, kind = os.path.basename(f)[:-4].split('-')
    im = Image.open(f).convert('RGBA')
    put(im, f'pet2-{key}-{stage}-{kind}.png'); put(im.transpose(Image.FLIP_LEFT_RIGHT), f'pet2-{key}-{stage}-{kind}-r.png')
    sizes[f'{key}-{stage}-{kind}'] = list(im.size)
    if stage == '1' and kind == 's':
        x = np.asarray(im).copy(); x[..., :3] = 0; put(Image.fromarray(x), f'pet2-{key}-1-s-x.png')
for f in sorted(glob.glob(os.path.join(ART, 'pet*-a.png'))):
    n = os.path.basename(f)[:-4]; key, stage = n.split('-')[1:3]
    if n.startswith('pet-') and f'{key}-{stage}-a' in sizes: continue   # the old picture of a redrawn stage
    im = Image.open(f).convert('RGBA')
    put(x2(im), n + '-x2.png'); put(flat(x2(im)), n + '-q2.png')
print(sizes)
