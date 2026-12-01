# Expansion plan: more moves and real training splits

**Goal:** show that Gentle Strength takes someone from their very first push-up to strong, advanced training, in calisthenics and in the gym.

## What the user asked for

- Many more moves, both calisthenics and gym, based on good research.
- Longer gym days that contain several different exercises.
- A choice of training days per week: 2 (gentle), 3, 4, 5, 6 or every day.
- A choice of effort: gentle, medium or heavy.

## How the work is done

- All work happens in **`dev/next/`**, a copy of the app. The live app (`index.html`, `fa/`, `dev/app.html`) stays untouched until the user says it is time to release.
- Each day writes a preview build to `dev/next/preview/`. Open `dev/next/preview/index.html` on the Mac to try it.
- Progress is recorded in `docs/expansion-log.md`. Every run reads it first and picks up the next unfinished step.

## Steps (one per day)

1. **Research and catalog.** Read reputable sources: well-known calisthenics progressions (the r/bodyweightfitness Recommended Routine, Overcoming Gravity-style progressions), proven gym programs (full body, upper/lower, push/pull/legs) and general guidelines on sets, reps, rest and frequency (ACSM, NSCA). Write `docs/research-notes.md` with:
   - about 40 new moves, each with id, name, category, level, equipment, primary and secondary muscles, 3 cues, an easier and a harder option, and source links;
   - weekly templates for 2 (gentle), 3, 4, 5, 6 and 7 days;
   - effort levels (gentle, medium, heavy) as sets × reps, rest and RPE;
   - typical session lengths (30–75 min).
2. **Calisthenics moves.** Copy `dev/app.html` to `dev/next/app.html` if it isn't there yet. Add about 15 animated calisthenics moves from the catalog, filling gaps from beginner to advanced (for example archer push-ups, Australian rows, L-sit to tuck planche, shrimp squats, Nordic progressions, dragon flag progressions, wall walks, skin-the-cat and similar).
3. **Gym and free-weight moves.** Add about 15 animated moves: barbell squat, bench press, deadlift, overhead press, barbell row, cable row and fly, lat pull-down variants, leg curl and leg extension, hip thrust machine, cable face pull, and similar. Add the equipment (barbell, rack, cable station) and draw props for them.
4. **Plan builder engine.** Add a setting for days per week (2 gentle, 3, 4, 5, 6, every day) and effort (gentle, medium, heavy) for the levels after Start. Map the days to splits: 2 = full body A/B; 3 = full body A/B/C; 4 = upper/lower; 5 = push/pull/legs + upper/lower; 6 = push/pull/legs twice; 7 = 6 days plus an easy mobility or walk day. Gym days use sets × reps with rest timers and run 40–75 min. Keep the timed circuits for calisthenics, keep everything pace-aware, and show total times everywhere.
5. **Content and player.** Fill every split with sessions at each level (Beginner → Advanced → Gym). Make the player handle sets (set N of M, rest timer, optional weight field). Logging stays compatible with existing history.
6. **Persian.** Translate every new string in `dev/fa/dict_extra.txt`. Build the preview and run `dev/check.py` on the Persian preview until it reports 0 misses and no errors.
7. **Quality check and summary.** Run a full click-through in both languages, take phone-size screenshots and fix layout problems. Update the README text in a draft (`dev/next/README-draft.md`). Write a short summary for the user in the log: what is new, the number of moves, and what to try in the preview.

## Motion clips (added 2026-12-01 at the user's request)

The user wants realistic video clips, made with an OpenAI model, next to the drawn figures. Every move from beginner to gym gets one, in a man and a woman version. This is ongoing: whenever moves are added, their clips are planned too. The drawn figure stays as an option.

**Folder:** `dev/next/media/`. It is not published until release.

- `cards/<id>.json` holds one motion card per move:
  - the view and timing;
  - the phases, with body positions;
  - the equipment and the muscles (primary red, secondary orange);
  - the man and woman look;
  - a `must_not` checklist;
  - a ready prompt.
- `QUEUE.md` lists the move ids that are waiting for clips.
- `inbox/` is where new clips arrive, named `<id>-m.mp4` and `<id>-w.mp4`. The user makes them, with Codex or a script; Claude can't call OpenAI from its workspace.
- `ok/` holds clips that passed review. `REVIEW.md` records what was wrong with rejected clips, so the redo can fix it.

**Every run, on top of its step:**

1. For each move added in that run, write its motion card and add the id to `QUEUE.md`.
2. If `inbox/` has clips, review them:
   - Pull out about 8 frames.
   - Compare them with the card's phases and `must_not` list, and check that the man and woman versions match.
   - Move good clips to `ok/`. For a bad clip, write the problems in `REVIEW.md` and keep its id in the queue.

**Extra steps after step 7:**

8. **Motion cards for the existing moves.** Write a card for every move that doesn't have one, most-used moves first.
9. **Video option in the app.** Do this once some clips are in `ok/`:
   - Add a setting, "Animation: Drawn / Video".
   - A move with an accepted clip plays it, man or woman by the figure setting. Other moves keep the drawn figure.
   - The muscle map and chips stay visible.
   - Clips load when a move opens; they are not pre-cached for offline.
   - Add the Persian strings.
   - If no clips have arrived yet, skip this step and come back to it.
