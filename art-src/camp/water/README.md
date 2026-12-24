# Camp: the underground waterside (fishing scene)

Confirmed by the user (2026-12-22). Not used by the mod yet.

- `bg.png`: the background, 240×135 cells at 1×. No hero, no pet: the waterside has no pet (the pets live at the campfire).
  Ledge top is row 76, the ledge's right edge is column 88, the water surface is row 97.
- `scene-m3.png`: the background with a hero on it (`heroes/fishing/sit-m3.png` + `rod-m3.png`), to show the placement. No line or float yet.
- `src/in.png`: the grid sent to Gemini (two finished sprites on flat navy).
- `tools/`: `mk.py` makes the input grid; `p/1.txt` asks Gemini to paint around the sprites; `p/2.txt`, in the same chat, removes the figures;
  `scene.py` reads the result at the middle of each cell (Gemini returned 5.6 px per cell) and puts the confirmed sprites on top, cell for cell.
  `g.sh` / `g.ps1.txt` drive Gemini in Chrome and find "copy image" inside the picture's options menu. They have the work folder's absolute paths in them.
  The full-size Gemini files are not in the repo.

- `line-float.png`: the line with the float at rest. Full 240×135 canvas, transparent, placed for the `m3` hero (the rod tip differs per hero).
  Confirmed (2026-12-24). Made by `p/float.txt` on a 120×88-cell crop at 11×, then `tools/piece.py` keeps only the bright or red cells that changed.
  The other floats, the rods and the bite are in `../fishing/`.
  `tools/acct.sh <n>` opens Gemini with another signed-in account when one refuses.
