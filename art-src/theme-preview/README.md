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
