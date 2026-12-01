# Expansion log

Each run adds a dated entry: the step number, what was done, what was tested and what is left.

## 2026-11-30: set up
- Added the dev tools (`dev/build.py`, `dev/check.py`, the Persian dictionary) and this plan.
- Next: step 1, research and catalog.

## 2026-12-01: step 1, research and catalog (done)
- Wrote `docs/research-notes.md`:
  - **43 new moves**: 25 calisthenics and 18 gym/free-weight. Each has an id, name, category, level, equipment, primary and secondary muscles (MU keys), 3 cues, an easier and a harder option, animation notes (which base pose to copy) and sources.
  - The moves are marked for when they go in: **16 ★ for step 2** (calisthenics), **16 ★ for step 3** (gym), and 11 "next" candidates.
  - All ids were checked: no clashes with the 83 existing moves, and all muscle keys are valid.
- Also in the notes:
  - New equipment, category and prop list (`lowbar`, `wheel`, `barbell`, `cable`; category `bb`; props `rack`, `cable`, `incline`, `legcurl`, `legext`, `assist`).
  - Week templates for 2 (gentle), 3, 4, 5, 6 and 7 days, with slot patterns and move pools per level.
  - The effort table (gentle, medium, heavy): RPE / reps in reserve, sets, reps, rest, weekly sets and progression.
  - Session-length estimates (about 30–75 min for gym days).
  - Notes on pace and rest for step 4.
- Sources: the r/bodyweightfitness Recommended Routine, Overcoming Gravity charts, BWF Progressions v5.4, ACSM 2026 (through two summaries; the paper itself was blocked) and 2009, NSCA rest intervals, the RIR-based RPE scale, Schoenfeld frequency and load reviews, WHO 2020, PHUL, Metallicadpa PPL and GZCLP. The notes say which pages could not be opened this run.
- Created `dev/next/app.html` as an unchanged copy of `dev/app.html`, and built the preview (`dev/next/preview/`, cache v99).
- Tests: `check.py` English: 0 page errors. Persian: 0 translator misses, 0 page errors. Phone-size (390×844) screenshots of Today in English and Persian look right. No screens changed in this step.
- Next: step 2. Add the 16 ★ S2 calisthenics moves to `dev/next/app.html` with animations (and the new `lowbar` prop), plus their Persian lines.
