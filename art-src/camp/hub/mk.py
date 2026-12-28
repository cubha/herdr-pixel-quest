"""The camp scene without its painted-in hero.

    python3 art-src/camp/hub/mk.py      (then art-src/camp/mod_art.py)

The wide scene (art-src/camp/wide/camp-1x.png, 288x162 cells) was painted with the apprentice
(heroes/campfire/sit-m1.png) in it, cell for cell at (91, 75). His cells are filled from the
scene itself: wall cells from the same column two brick rows up, floor cells from the floor
to the left. Writes art-src/camp/wide/camp-nohero-1x.png; mod_art.py lays the player's own
hero (rank x sex) there instead, every one with the same near foot corner (128, 132).
"""
import os
from PIL import Image
A = os.path.abspath(os.path.join(os.path.dirname(__file__), '..')) + '/'
AT, FLOOR, ROWS, SIDE = (91, 75), 113, 20, 40      # floor line; two brick rows; how far left the floor is taken from
hub = Image.open(A + 'wide/camp-1x.png').convert('RGB')
m1 = Image.open(A + 'heroes/campfire/sit-m1.png').convert('RGBA')
# The painted hero is the confirmed sprite, cell for cell: anything else and the hole would be wrong.
assert all(hub.getpixel((AT[0] + x, AT[1] + y)) == m1.getpixel((x, y))[:3] for y in range(57) for x in range(37) if m1.getpixel((x, y))[3] > 200)
hole = {(AT[0] + x, AT[1] + y) for y in range(57) for x in range(37) if m1.getpixel((x, y))[3]}
out = hub.copy()
for x, y in sorted(hole, key=lambda q: q[1]):
    step = (0, -ROWS) if y < FLOOR else (-SIDE, 0)
    q = (x + step[0], y + step[1])
    while q in hole: q = (q[0] + step[0], q[1] + step[1])
    out.putpixel((x, y), out.getpixel(q))
out.save(A + 'wide/camp-nohero-1x.png')
