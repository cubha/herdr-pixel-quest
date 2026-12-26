# Zone decorations, second pass (mockups — not in the mod yet)

Same idea as `art-src/seasons/`: the decorations that ship today look coarse next to the new season
mockups, so the zones were redone as Gemini pixel art on the same grid (249×140 cells a half, 6 px a cell).

What is here:
- Five zones drawn new: dark (also used by the light theme), crystal, ice, lava, moss.
  `zgen.py` writes the prompts (`p/p-z-<zone>-<L|R>.txt`), `raw/s-z-*` is what came back,
  `mk.py <name> <cyan|magenta> r g b [zone]` builds `out/deco-z-<zone>.png` and a preview.
  Multipliers: dark 0.8 0.8 0.8 · crystal 0.8 0.78 0.82 · ice 0.76 0.8 0.84 · lava 1 1 1 · moss 0.8 0.8 0.78.
  The dark zone came back with a 15-cell floor on the right half; that half was moved down 10 cells by hand.
- Throne: the shipped picture was given to Gemini as the input ("same design, richer"), which keeps its
  identity. The first answer (`raw/s-th-*`) was drawn finer than the grid and smeared when read by cell,
  so it was sent back once more ("same picture, crisp on the 249×140 grid") → `raw/s-th2-*`.
  `throne_mk.py` puts the halves together → `out/deco-throne-new.png`.
- Reborn (astral), stage 3 only: the sky, galaxy and star path of the shipped picture stay.
  Only the tree, the floor and the crystal clusters are swapped in from `raw/s-a3b-R.png`
  by `astral_mk.py` → `out/deco-astral3-new.png`. Stages 1, 2, 4 and 5 are not done.

Review rules so far: the zone is the main thing and the season only an extra; a floor strip that is
thick or stepped is rejected; the reborn theme must keep its identity (tree and floor only).

The scripts were run in a work folder outside the repo and still carry its paths; fix the paths before running.

Known flaws: a couple of black holes in the throne treasure heap, the gold floor line is not level
across the middle, the Gemini mark is left on a few pictures (lava heap), the lava heap is small.

Still to do before it goes into the mod: user sign-off, the light theme tint, the five window widths,
the flat lumps that are baked into `tablet-*`, the head strip and heaps.
