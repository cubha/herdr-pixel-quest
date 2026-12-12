# Camp pets: twelve pets, three growth stages each

Accepted by the user (2026-12-12). Not used by the mod yet.

These are larger, more detailed versions of the twelve pets for the camp scene. They sit beside the camp heroes (`../heroes/campfire`).

- `<pet>-<stage>.png`: one pet alone, original size (1×). Scale by whole numbers only. Stages are 1 (baby), 2 (grown), 3 (elder).
  Pets: `slime`, `goldslime`, `cat`, `crownkit`, `owl`, `rooster`, `mushroom`, `ghost`, `ember`, `mimic`, `bat`, `dragon`.
  `mimic-4.png` is an extra mimic sprite from the work folder; the camp cut does not use it.
- `sheet-x4.png`: the camp cut at 4×, one band per stage (hero, campfire, back row, front row).
- `tools/`: the scripts and prompts (`p/`) of the last round. They have the work folder's absolute paths in them.
  Order per pet: `mk6.py` (input grid, 200×80 cells at 8×) → `q4.sh` / `g4.sh` (Gemini) → `rd4.py` or `rd5.py` (read the grid at cell centres, cut the three sprites out) → `cut.py` (camp cut).
  The full-size Gemini files are not in the repo.

How the level of detail was matched: words and numeric measures did not control Gemini's level of detail. What worked was to put pets that the user had already accepted into the same picture as the reference, and to ask for the same level.

- `rooster`, `owl`, `mimic`, `bat`, `dragon`: the first accepted versions, unchanged.
- `ghost`, `ember`, `mushroom`: repainted in place (`p/ghost.txt`, `p/ember.txt`, `p/mushroom.txt`).
- `slime`, `goldslime`, `cat`: repainted in place beside two accepted pets (`p/slime.txt`, `p/goldslime.txt`, `p/cat.txt`).
- `crownkit`: painted again from scratch beside the elder `cat`, at the cat's body sizes (`p/ck3.txt`).

Not checked: whether any outline is two cells thick.
