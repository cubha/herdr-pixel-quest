# Theme preview: zone × season × time (mockup viewer)

Open `index.html` through a local server (`python3 -m http.server`) and switch zone, season and time
with the buttons. "Throne (refined)" and "Reborn (refined)" are the new mockups from `art-src/zone-deco/`.

- `bg-*.jpg` — the shipped backgrounds; `z-<zone>.png` — zone decoration (throne and astral are the
  shipped ones, throne2 and astral2 the new ones); `s-<season>.png` — season decoration.
- `prop-<season>.png` — one large season prop; `mini-<season>-<1..6>.png` — small props for spring,
  summer, autumn and halloween (5 and 6 hang from the top). Cut out of `art-src/seasons/raw/s-props.png`
  and `s-minis.png`. `mini-halloween-6` (spider) came out broken and is not used.
- `comp.py` — builds `c-<zone>-<season>.png`. The zone is drawn in front. The season's top hangs behind
  the zone's rim, the season's floor shows only as a thin layer laid on top of the zone's floor
  (3 cells for snow, 4 for the others), the large prop stands left of the zone's heap, and the small
  props go on the right half only. `sheet.py <zone>` writes ×3 sheets for checking by eye.

Known flaws: with a season on, throne and reborn get an 8-cell season strip at the bottom (they have no
floor strip of their own); the small props are about 20 cells tall, more than the 3–8 cell rule.

## Third pass (v1.3.1): into the mod

- Props were asked for again on the same grid ("every prop one connected piece, stems at least one cell":
  `art-src/seasons/raw/s-minis2.png`, `s-props2.png`) and are read by the most common colour in each
  cell (`props_mk.py`), so thin stems no longer vanish. The winter prop is now a snowman.
- `float.py` finds pieces that touch nothing; `fix_z.py` clears crumbs and small holes in the zone art;
  `astral_edge.py` replaces the black outline around the reborn crystals with dark teal.
- `comp.py` takes a width (`comp.W`, in cells): the plain middle (cells 130–317) is cut out for narrow
  boxes or mirrored out for wide ones, so both corners stay whole.
- `look_mk.py <mods/pixel-quest/art/look>` writes `deco-<zone>-<season>-<bucket>.png` for the five box
  shapes. The light look uses the dark zone's art; its snow is shaded blue-grey to show on pale stone.
- Not in the mod yet: the reborn sanctum (only stage 3 is redrawn), the sidebar's cap and pile strips.
- v1.3.2: the sanctum of stars follows the season too. `look_mk.py` lays the season's hanging strip and
  props over each shipped stage scene (`deco-sanctum<1..5>-none-<bucket>.png`), without touching its
  floor, and writes `deco-sanctum<n>-<season>-<bucket>.png`. The scenes themselves are the shipped ones;
  the redrawn stage 3 (`z-astral2.png`) is still a mockup.
