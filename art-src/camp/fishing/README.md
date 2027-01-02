# Camp: fishing (bite, reel-in, gear, fish)

Confirmed by the user (2026-12-24). Not used by the mod yet. The scene itself is in `../water/`, the sitting heroes in `../heroes/fishing/`.

## How a catch goes

Wait → bite (the float shakes left and right, an exclamation bubble appears above the hero) → click or Space opens a zoomed window →
stop the moving marker inside the green zone the needed number of times → a card shows the fish, its name and its grade.
`mock/index.html` is the confirmed mock, playable as it is. `mock/page.py` builds it from the pieces here.

## Pieces

A scene is the background + `sit-<n>.png` + a rod piece + a line-and-float piece. Changing gear swaps a piece; the scene is never drawn again.

- `gear/rod-m3-{2,3,4}.png`: oak, steel and abyss rods. Same canvas as `heroes/fishing/rod-m3.png` (59×63, placed at (63,25) on the 240×135 scene).
  `gear/rod-<hero>-{2,3,4}.png`: the same three rods for the other nine heroes, each on that hero's own rod canvas (`heroes/fishing/rod-<hero>.png`).
- `gear/float-{2,3,4}.png`: feather, crystal and starlight floats on the confirmed line. Full 240×135 canvas, transparent.
  The first float (cork) is `../water/line-float.png`. Only the float cells differ from it.
- `zoom/zoom-bg.png`: the water of the zoomed window, 240×135 cells. The mock shows rows 30 to 125.
- `zoom/zoom-float.png`, `zoom-float-{feather,crystal,star}.png`: the large float for each of the four floats, same canvas, transparent.
- `fish/f01.png` … `f12.png`: the twelve fish, about 50×30 cells, transparent. `fish/sheet-fix.png` is the 256×144 sheet they were cut from.
  Order: cave minnow, blind cavefish, moss carp, stone loach, pale crayfish (common) / lantern carp, bone fish, torch trout, glass eel (uncommon) /
  crystal catfish, ghost carp (rare) / abyss dragon carp (legendary). The fish log's shape of a fish not caught yet is the fish all black, made by `../mod_art.py`.

## Numbers

Grades: common / uncommon / rare / legendary. Green zone 30 / 22 / 16 / 12 % of the bar, one sweep 1.6 / 1.3 / 1.1 / 0.95 s, hits needed 2 / 3 / 3 / 4.
Each hit makes the sweep 0.85× as long. Grade colours `#d8d2c0`, `#7fd08a`, `#6ab0ff`, `#ffc94a`.

| Rod | Green zone | Line breaks at miss | Price |
|---|---|---|---|
| Worn (start) | ×1 | 2nd | — |
| Oak | ×1.15 | 2nd | 500 G + 10 common fish |
| Steel | ×1.3 | 3rd | 1,500 G + 10 uncommon fish |
| Abyss | ×1.5 | 3rd | 3,000 G + 8 rare fish |

| Float | Grade chance (C/U/R/L) | Time to react | Wait for a bite | Price |
|---|---|---|---|---|
| Cork (start) | 60 / 27 / 10 / 3 % | 2.5 s | 3–7 s | — |
| Feather | 52 / 31 / 13 / 4 % | 3 s | 3–6 s | 300 G + 6 common fish |
| Crystal | 44 / 34 / 17 / 5 % | 3 s | 2–5 s | 900 G + 6 uncommon fish |
| Starlight | 36 / 36 / 21 / 7 % | 3.5 s | 2–5 s | 2,000 G + 5 rare fish |

All six cost 8,200 G. Each needs the one before it. Nothing is sold back, and fish cannot be sold for gold.
Bait is planned as a consumable that gold does not buy (bounties, dungeons); it is not in the mock.

`tools/sim.py` gives the chance to land each grade with each rod. It assumes a press error with σ = 0.04 s, which is not measured.

## Tools

The scripts hold the work folder's absolute paths. The full-size Gemini files are not in the repo.

- `tools/p/g2.txt`, `g3.txt`, `g4.txt`: ask Gemini to change the rod and the float on the confirmed scene (120×88-cell crop at 11×). `g4f.txt`: the starlight float alone, with a bright body.
- `tools/gear2.py`: reads those results cell by cell and keeps only the rod cells (in the rod piece's canvas) and the float cells (on the confirmed line).
  The start rod on the scene differs from the confirmed scene in 0 cells.
- `tools/rods_mk.py`, `tools/p/rods-{a,b}{2,3,4}.txt`, `tools/rods_cut.py`: the three rods for the other nine heroes. Six heroes on one navy sheet (210×140 cells at 6×), the first being `m3` with the confirmed new rod as the reference; Gemini redraws only the other rods.
  `rods_cut.py` reads the result cell by cell and keeps the cells that differ from the sheet without rods, around each hero's own rod line (cells over the body only when they differ a lot; nothing to the right of the tip).
  One of the six requests came back redrawn and shifted (65% of cells unchanged instead of 97%) and was asked again.
- `tools/sink.py`: lowers the starlight float into the water. It stood whole on the surface.
- `tools/p/zoom*.txt`, `tools/zoom.py`: the zoomed window. `zoom.py` writes `zoom-bg.png` with Gemini's mark still on it; the mark was filled with water colour afterwards (29 cells), so do not overwrite the file here.
- `tools/p/f-feather.txt`, `f-crystal.txt`, `f-star.txt`, `tools/zoomgear.py`: the large floats, swapped into the confirmed large-float piece.
- `tools/p/fish.txt`, `fish12.txt`, `tools/fish.py`: the fish sheet (restored to a clean 256×144 grid with Retro Diffusion's Pixel Fixer) cut into twelve; the legendary fish was asked for again alone, because Gemini's mark covered it.
