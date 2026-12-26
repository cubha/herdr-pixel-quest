# Season decorations, second pass (mockups — not in the mod yet)

The season decorations that ship today are drawn by code (`art-src/gen_look.py`) and look coarse.
These are the replacement mockups: pixel art from Gemini, on the same grid for all six seasons.

Rules that came out of review:
- The decoration must stay narrow, or the terminal text gets hard to read: the top hangs 3–8 cells,
  the bottom is a 5-cell strip, and only the right corner has a heap (about 30 cells).
- Every season uses the same dot size (one dot = one cell = 2 screen px at the 136 size) and a muted tone.
  A prompt that only names the grid gives a different dot size each time; the prompts here pin
  "one art pixel = one cell" and give object sizes in cells.

Layout:
- `in/` — placeholder pictures sent to Gemini (249×140 cells, 6 px a cell; left half and right half).
  Flat cyan or magenta is the key colour, blue shapes mark where the decoration may go.
- `p/` — the prompts.
- `raw/` — what Gemini returned (1309×736). The Gemini mark is still on some of them.
- `mk.py` — reads the two halves cell by cell, drops the key colour, places them on 498×366 cells,
  doubles to 996×732 and darkens to fit the dungeon light. Also writes a preview with fake terminal text.
- `out/deco-<season>.png` — the overlay; `out/prev-<season>.png` — the preview on `tablet-dark-night`.

Multipliers used (r g b): spring cyan 0.76 0.76 0.80 · summer magenta 0.74 0.78 0.78 ·
autumn magenta 0.78 0.76 0.76 · halloween cyan 0.78 0.76 0.78 · xmas magenta 0.72 0.74 0.80.
Winter was the first one and was put together by hand (0.60 0.66 0.82); its `out/` files are that approved copy.

Still to do before it goes into the mod: remove the Gemini mark, the light theme, the other zones,
the five window widths (85–210), the head strip (`cap-*`), and the seam between the two halves.

Added later:
- `out/deco-winter-xmastone.png` — winter recoloured to the Christmas snow (the first one was too blue).
- `in/in-props.png`, `p/p-props.txt`, `raw/s-props.png` — one large prop a season;
  `in/in-minis.png`, `p/p-minis.txt`, `raw/s-minis.png` — small props for spring, summer, autumn, halloween.
  They are cut out and put on the zones in `art-src/theme-preview/`.
