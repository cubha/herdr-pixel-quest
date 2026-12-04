# Camp heroes: sitting by the campfire

Accepted by the user (2026-12-04). Not used by the mod yet.

The pose is cross-legged with one knee up: the far leg lies folded on the ground, the near knee stands, the near forearm rests on it. Nothing in the hands.

- `sit-<n>.png`: the hero alone, original size (1×). Scale by whole numbers only.
- `sheet-x5.png`: all ten at 5×.
- `src/`: `g-<n>.png` is what Gemini drew (standing hero, sitting hero, campfire, slime), read back at 1× on the 180×84 grid.
  `scene-<n>.png` is the right part with the confirmed head on. The campfire and slime in it are placeholders, not final art.
  The full-size Gemini files are not in the repo.
- `tools/`: the scripts and prompts (`p/`). They have the work folder's absolute paths in them.
  Order per hero: `mk.py` (input grid) → `runD.sh` (Gemini; `p-D-cape.txt` for `m5` and `f5`) → `rd.py` (read the grid, put the confirmed head on, cut the hero out). `rd.py` takes its helpers from `fire.py`.

The head is the confirmed standing sprite's head, cell for cell.

Known flaws: `f4`'s raised knee is lower than the others'. `m2` and `f2` stretch the far leg more than `m1` does.
