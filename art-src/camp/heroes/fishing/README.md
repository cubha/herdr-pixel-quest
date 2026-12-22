# Camp heroes: sitting with a fishing rod

Confirmed by the user (2026-12-22). Not used by the mod yet.

- `sit-<n>.png`: the hero sitting, without the rod. `rod-<n>.png`: the rod and the hand cells that go with it.
  Both share one canvas per hero: draw the rod at the same offset on top of the sit sprite.
  Original size (1×). Scale by whole numbers only.
- `sheet-x4.png`: standing, sitting, sitting with the rod, for all ten.
- `src/`: what Gemini drew, read back at 1×. `fish-<n>` has the rod, `norod-<n>` is the same picture with the rod removed,
  `g-*-full` are the grids sent in. The full-size Gemini files are not in the repo.
- `tools/`: the scripts and prompts (`p/`) that made these. They have the work folder's absolute paths in them; `lib/` holds the helpers they import.
  Order per hero: `chain.sh` (Gemini: fishing pose, then rod removed) → `split.py` → `head.py` → `refill.py` → (`fix.py`) → `edge.py` → `line.py`.

The head is the confirmed standing sprite's head, cell for cell (`head.py`); only `m1` keeps the head Gemini drew.

In `sit-f5.png` Gemini left the rod's butt on the thigh. Those cells were moved to `rod-f5.png`, and the gap was filled with the nearest armor cells' colors (not by `tools/`).
