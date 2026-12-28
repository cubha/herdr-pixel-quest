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

## Reborn sanctum, all five stages (after v1.3.2 — in the mod's art folder, not released yet)

The five stage scenes now share one sand field, and each gets its tree and crystals redrawn.
- Tree and crystals: `in/in-a<n>-R.png` (the shipped scene's bottom right 249×166 cells) + `p/p-a<n>-R.txt` → `raw/s-a<n>-R.png`.
- Sand field, one for all stages, drawn in three windows so the style carries across the join:
  left half `s-g-L`, the middle `s-g-A` (its left 100 cells are L's right end), the right half `s-g-B`
  (same trick), and `s-g-C` = B with the tree and crystals taken out. The field is L + A + C.
- `astral5_mk.py <raw> <shipped art/look> <out>` puts them together for the five widths: the shipped sky,
  galaxy and star trail stay; the field replaces the old ridge; tree and crystals are moved column by
  column to stand on the new field; the black outline becomes dark teal; Gemini's glow, ridge and mound are dropped.
  It needs the scenes as shipped in v1.3.2 (`git show v1.3.2:mods/pixel-quest/art/look/deco-astral<n>-none-<bucket>.png`).
- Then `theme-preview/look_mk.py <art/look> astral` lays the seasons over the new scenes.
Known flaws: stage 5's small twigs are broken in places and a pale wedge is left at its trunk foot; the old
twigs on the left half of stages 4 and 5 are still the shipped ones; faint darker columns beside the trunks.

Second pass on the same five stages (also not released): `astral5b_mk.py <raw> <astral5_mk output> <out>` takes the
ground and what stands on it from `raw/s-b<n>.png` — Gemini's redraw of the bottom right 249x166 cells of the
first-pass scene (`in/in-b<n>.png`, prompt `p/p-b<n>.txt`): roots that grip the sand, and crystal clusters in the
tree's own teal. The sky stays. Then `theme-preview/look_mk.py <art/look> astral` for the seasons; in the sanctum
the season props now look for the flattest sand so they do not land on a crystal.
Third pass, crystals only: the fans of the second pass were too regular, so `in/in-c<n>.png` (the second-pass scene)
went back with `p/p-c<n>.txt` (no two growths alike, leaning, broken, crowded then bare sand). `astral5b_mk.py` now
reads `raw/s-c<n>.png`; `raw/s-b<n>.png` is kept as the step in between.
Fourth pass: the crystals stood too tall and only beside the tree, and the roots arched up, which hides more of the
terminal. `raw/s-d<n>.png` (from `in/in-d<n>.png`, `p/p-d<n>.txt`) has flat roots and small low crystals; `raw/s-e1`,
`s-e2` are two strips of the bare left field with small crystals, from which `astral5b_mk.py` plants a share per stage
(2 of 20 at stage 1, all at stage 5) so the wide boxes are not empty on the left. `s-b`/`s-c` are gone (superseded).
