# Camp pets by the campfire: firelight shading

Accepted by the user (2026-12-21), all thirteen pets. Not used by the mod yet.

These are the camp pets (`../`) with only the inside shading repainted for the campfire scene: warm on the fire side (the fire is to the LEFT), a soft shadow on the right and underside, no pure white shine. Outline, eyes, mouth and size are the accepted sprites' cells, unchanged.

- `<pet>-<stage>.png`: 1×, stages 1 to 3. Pets: `slime`, `goldslime`, `mushroom`, `bat`, `cat`, `ghost`, `ember`, `mimic`, `dragon`, `owl`, `rooster`, `crownkit`, `star` (the moon-cloak spirit; its flat source is only in the work folder).
- `scene-1x.png`: the camp scene (hero, campfire) at 1×, 180×68. A pet stands with its feet on row 60, centred on column 135.
- `tools/`: scripts and prompts (`p/`) of the last round, with the work folder's absolute paths in them.
  Order per pet: `mk2.py` (the three stages placed right of the fire, 200×80 cells at 8×) → `q4.sh` / `g4.sh` / `g2.ps1.txt` (Gemini) → `rd2.py` (read cell centres, put the new colours only on the sprite's inner cells).

What the user asked for: the first round (dark shadow mass like the hero) was "too toned down" for `slime`, `goldslime`, `cat`, `dragon`, `ghost`; a weaker round lost the firelight. The accepted prompts keep the body colour, make the fire side clearly warm and keep the shadow soft.

`ember` is the exception to "outline unchanged": the flat sprite has a second ring of dark maroon cells just inside the black outline (62, 90, 99 cells per stage), which read as a thick border. Here that ring is repainted bright red-orange (`RING=1 python3 rd2.py ember`, prompt `p/re-ember.txt`), and the body stays as bright as the flat sprite: it glows by itself, so it gets no dark shadow.
