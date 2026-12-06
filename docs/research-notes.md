# Research notes: new moves, training splits and effort levels

Written 2026-12-01 for step 1 of `docs/expansion-plan.md`. This is the reference for steps 2–5. Source tags like **[RR]** point to the list at the end.

**How to read the catalog.** Each move uses the app's own fields, so it can go straight into `def(...)`:

- **level:** 0 Start · 1 Beginner · 2 Intermediate · 3 Advanced · 4 Gym (the same scale as `def`).
- **muscles:** `primary | secondary`, using the `MU` keys (`chest abs back lowback shoulders biceps triceps forearms glutes quads hams calves`).
- **eq** uses the `EQ` keys. New keys are marked *new* and listed in "New equipment, categories and props".
- **flags:** `each` (per side), `side` (alternate sides), `plank` (a hold), `alt` (band alternatives), `noGround` (hanging).
- Cues are short and imperative with no full stop; easier and harder options are one sentence each, as in the app.
- Cues avoid seconds on purpose (for example "lower as slowly as you can"), so no time in a cue has to follow the pace setting.
- **★ S2** = add in step 2 (calisthenics, 16 moves); **★ S3** = add in step 3 (gym, 16 moves); **next** = good candidates if time allows, or for step 5.
- **Animation** notes name the existing base poses in `app.html` to copy (`ST` stand, `PU` push-up, `PL` plank, `HG`/`PT` hang and pull-up top, `DP` dip, `PK` pike, `HS` handstand, `CR` crow, `HO` hollow, `B0` bridge, `TR` table row, `BN` bench, `LPD` pull-down, `RD` hinge, `SQ` squat). The figure is side view only. For moves that happen side to side (archer push-up, lateral raise), the notes say how to show them from the side.

The app already has 83 moves (`def` calls). Everything below is new. The ids were checked against the existing list.

---

## 1. Calisthenics moves (25)

The order follows the progression ladders. The gaps they fill:

- **Push:** wall → counter → knee → push-up *(existing)* → **diamond** → **decline** → **archer** → pseudo-planche *(existing)*.
- **Dip:** **support hold** → **dip negative** → dips *(existing)*.
- **Vertical push:** pike *(existing)* → **elevated pike** → **wall walk** → wall handstand *(existing)*.
- **Pull:** dead hang → scap pull → negatives *(existing)* → **chin-up** → pull-up *(existing)*.
- **Row:** table row *(existing)* → **Australian row** → **tuck front lever**.
- **Squat:** chair → squat → split → Bulgarian *(existing)* → **shrimp** → box pistol *(existing)* → **pistol**.
- **Hinge:** bridge → single-leg bridge *(existing)* → **bridge walkout** → Nordic negative *(existing)*.
- **Core:** **reverse crunch** → **hollow rock** → **ab wheel** → **tuck dragon flag** / **toes-to-bar**.
- **Skills:** **planche lean** → crow *(existing)* → **tuck planche**; **skin the cat**.

### `wallSit` — Wall sit ★ S2
- str · level 0 · eq `wall` · quads | glutes calves · flags `plank`
- Cues: Lean your back flat on the wall, feet a step away · Slide down until your knees bend about halfway, or to a right angle · Knees over your ankles; breathe and hold
- Easier: Stay higher, with less knee bend. Harder: Go down to a right angle, or hold longer.
- Animation: back against the `wallL` prop; trunk upright, thighs near level, shins vertical; a small breathing bob.
- Sources: [ACE] (isometric squat); fills the level-0 legs slot before the chair squat.

### `australianRow` — Australian row ★ S2
- str · level 1 · eq `lowbar` *(new)* · back biceps | shoulders forearms abs glutes
- Cues: Hang under a hip-high bar, heels on the floor, body straight · Pull your chest to the bar, squeezing your shoulder blades · Lower slowly until your arms are straight
- Easier: Use a higher bar or bend your knees (table row). Harder: Put your feet on a box, then try archer rows.
- Animation: like `TR` but with straight legs and the heels as the pivot; new `lowbar` prop at about hip height.
- Sources: [RR] row progression (vertical row → incline row → inverted row → wide row); [OG] Rows, ring rows L2, wide rows L3; [BWF] horizontal pull.

### `supportHold` — Support hold ★ S2
- str · level 1 · eq `dip` · triceps shoulders | chest abs forearms · flags `plank`
- Cues: Press up on the bars, arms locked straight · Push your shoulders down, away from your ears · Body still, legs together; breathe
- Easier: Keep your toes lightly on the floor or chairs. Harder: Dip negatives.
- Animation: the top frame of `DP`, held with a small breathing bob; `dipbars` prop.
- Sources: [RR] dip progression, rung 1 (support hold → negative dip → dip); [OG] Dips L1; [BWF] vertical push, row 1.

### `reverseCrunch` — Reverse crunch ★ S2
- core · level 1 · eq `mat` · abs | quads
- Cues: Lie on your back, knees bent at a right angle above your hips · Curl your hips off the floor, bringing your knees toward your chest · Lower slowly without arching your back
- Easier: Make the curl smaller, tapping your feet to the floor. Harder: Straighten your legs more, then try hanging knee raises.
- Animation: start from `DB`-style supine; the pelvis rotates up 20–30°, the knees travel toward the chest; the arms stay flat on the floor.
- Sources: [ACE]; a floor step before `hangKnee`.

### `hamWalkout` — Bridge walkout ★ S2
- str · level 1 · eq `mat` · hams glutes | lowback abs
- Cues: Start in a glute bridge, hips high · Walk your heels out in small steps, keeping your hips up · Walk back in before your hips drop
- Easier: Walk out less far. Harder: Single-leg bridge, then Nordic curl negatives.
- Animation: `B0` bridge; the feet step out in 3 small frames (knees open to about 150°), then back.
- Sources: fills the gap in the [RR] hinge ladder (bodyweight RDL → single-leg deadlift → banded Nordic → Nordic). It's a common hamstring drill, not a named rung.

### `diamondPush` — Diamond push-up ★ S2
- str · level 2 · eq `mat` · triceps chest | shoulders abs
- Cues: Hands close together under your chest, fingers and thumbs forming a diamond · Elbows stay close to your ribs as you lower · Chest to your hands, body straight, then press up
- Easier: Do them on your knees, or with your hands on a counter. Harder: Pseudo-planche push-up.
- Animation: copy the `PU` frames with the hand target under the sternum, not the shoulders; the elbows stay back.
- Sources: [RR] push-up progression (wall → incline → push-up → diamond → pseudo-planche); [OG] Pushing L2.

### `dipNeg` — Dip negative ★ S2
- str · level 2 · eq `dip` · chest triceps | shoulders abs
- Cues: Start at the top of a support hold · Lower as slowly as you can until your shoulders are just below your elbows · Step or jump back to the top and repeat
- Easier: Support hold, or a shorter range. Harder: Full parallel-bar dips.
- Animation: the `dips` frames with a long lowering (wait about 3) and a quick reset to the top.
- Sources: [RR] dip progression, rung 2; [OG] Dips L2–L3 (eccentric dips); [BWF] "Dip Neg".

### `wallWalk` — Wall walk ★ S2
- skill · level 2 · eq `wall` · shoulders triceps | abs back
- Cues: Start in a push-up position with your feet at the wall · Walk your feet up the wall as your hands walk in · Stop where you feel strong, then walk back down slowly
- Easier: A pike hold with your feet on a box. Harder: Chest-to-wall handstand hold.
- Animation: 3–4 frames from `PU` (feet against the wall prop) through a steep incline to near-`HS` chest-to-wall, then reverse.
- Sources: [OG] Handstand chart, wall handstand L1–L3; [BWF] vertical push.

### `hollowRock` — Hollow rock ★ S2
- core · level 2 · eq `mat` · abs | quads shoulders
- Cues: Get into your hollow hold: lower back pressed down, arms by your ears · Rock gently from shoulders to hips · Keep the shape; don't let your back arch
- Easier: Hollow hold with bent knees. Harder: Longer, slower rocks, then tuck dragon flags.
- Animation: the `HO` pose with the whole body tilted ±6° around the hips (rock frames).
- Sources: a gymnastics conditioning drill that extends `hollowHold` ([BWF] core lists the hollow hold). Not a named rung in [RR] or [OG].

### `archerPush` — Archer push-up ★ S2
- str · level 3 · eq `mat` · chest triceps | shoulders abs · flags `side`
- Cues: Hands very wide, fingers turned slightly out · Lower toward one hand while the other arm stays straight · Press back up and switch sides
- Easier: Wide push-ups, or archer push-ups on your knees. Harder: One-arm push-up negatives.
- Animation (side view): the near arm bends as in `PU` while the far arm (`A2`) stays straight, reaching wider; the body lowers a little less than in a full push-up.
- Sources: [OG] Pushing L6 (rings turned out, archer; the floor version is easier); [BWF] horizontal push, mid-list.

### `chinUp` — Chin-up ★ S2
- str · level 3 · eq `bar` · back biceps | forearms abs · flags `noGround`
- Cues: Hang with your palms facing you, hands shoulder-width apart · Pull your chest toward the bar until your chin is over it · Lower all the way to straight arms
- Easier: Chin-up negatives, or a band for help. Harder: Pull-ups, then archer pull-ups.
- Animation: reuse `HG` → `PT`, with the elbows a little more in front (underhand grip); `bar` prop.
- Sources: [OG] bar pull-ups L2–L3; [RR] pull-up progression (scap pull → arch hang → negative → pull-up).

### `tuckFL` — Tuck front lever ★ S2
- skill · level 3 · eq `bar` · back abs | shoulders forearms biceps · flags `plank`, `noGround`
- Cues: Hang with straight arms, then pull the bar down toward your hips · Tuck your knees to your chest and lean back until your back is level · Keep your arms straight; hold, then lower with control
- Easier: Tuck hang with your knees up. Harder: Advanced tuck with a flat back, then one leg out.
- Animation: new pose. The trunk is horizontal under the bar, hips at shoulder height, knees tucked, and straight arms angled about 45° from the bar to the shoulders.
- Sources: [OG] Front Lever L4; [RR] row progression ends at the tuck front lever (static holds move on at 3 × 30 s); [BWF] front lever block.

### `skinCat` — Skin the cat ★ S2
- skill · level 3 · eq `bar` · shoulders back | abs biceps forearms · flags `noGround`
- Cues: Hang, tuck your knees and lift them through your arms · Rotate back slowly, going only as far as your shoulders feel comfortable · Come back the same way, then step down
- Easier: Tuck hang with knees to chest. Harder: Pause in the German hang, then a tuck back lever.
- Animation: about 5 frames: `HG` → tucked and inverted (hips above the head) → German hang (body below and behind the bar, arms behind) → back again.
- Sources: [OG] Back Lever chart, German hang L1 and skin the cat L2; [BWF] horizontal pull, rows 1–2.

### `tuckPlanche` — Tuck planche ★ S2
- skill · level 3 · eq `parallettes` · shoulders chest | abs triceps forearms · flags `plank`
- Cues: Hands on the parallettes, arms locked, shoulders leaning past your hands · Push the floor away and round your upper back · Lift your feet with your knees tucked, hips at shoulder height
- Easier: Planche lean, or crow pose. Harder: Advanced tuck planche with a flat back.
- Animation: start from `CR` but with straight arms; the hips rise to shoulder height and the knees tuck under the chest. `parallettes` prop.
- Sources: [OG] Planche L5 (advanced tuck L6); [BWF] horizontal push.

### `shrimp` — Shrimp squat ★ S2
- str · level 3 · eq `none` · quads glutes | hams calves abs · flags `each`
- Cues: Stand on one leg and hold the other foot behind you · Lower until your back knee gently touches the floor, chest forward · Drive up through your standing foot
- Easier: Beginner shrimp: lower your knee to a cushion, free arm forward. Harder: Hold your foot with both hands, or hold a weight.
- Animation: a single-leg `SQ`. The rear shin is folded up, with the hand (`A2`) holding the foot; the front knee goes well forward.
- Sources: [RR] squat progression (assisted → squat → split → Bulgarian → shrimp); [BWF] legs: beginner, intermediate and advanced shrimp.

### `dragonTuck` — Tuck dragon flag ★ S2
- core · level 3 · eq `box` · abs | lowback shoulders back
- Cues: Lie on a bench and hold it behind your head · Lift onto your shoulders with your knees tucked, body off the bench · Lower slowly in one piece, hips straight
- Easier: Reverse crunches and hollow rocks. Harder: Advanced tuck with hips open, then a full dragon flag negative.
- Animation: on the `bench` prop. The hands are behind the head on the bench; the body pivots at the shoulders from about 70° to near flat over 2–3 frames.
- Sources: [BWF] core (tuck dragon flag negative → advanced tuck → dragon flag).

### `pistol` — Pistol squat (next)
- str · level 3 · eq `none` · quads glutes | hams calves abs · flags `each`
- Cues: Stand on one leg, the other leg straight out in front · Sit down slowly, arms reaching forward for balance · Drive up without letting your knee cave in
- Easier: Pistol squat to a box. Harder: Hold a weight at your chest.
- Animation: `pistolBox` without the box, going lower.
- Sources: [OG] Squats L4; [BWF] legs (after the assisted pistol).

### `declinePush` — Decline push-up (next)
- str · level 2 · eq `box` · chest shoulders | triceps abs
- Cues: Feet on a low box or step, hands under your shoulders · Body in one straight line from heels to head · Lower your chest to the floor and press up
- Easier: Regular push-ups. Harder: A higher box, then archer push-ups.
- Animation: `PU` with the feet raised on the `box` prop.
- Sources: [ACE] push-up variations. [BWF] lists the decline pike instead; this is the in-between step.

### `elevPike` — Elevated pike push-up (next)
- str · level 3 · eq `box` · shoulders triceps | chest abs
- Cues: Feet on a box, hips high so your body makes an upside-down L · Lower the top of your head toward the floor in front of your hands · Press back up through straight arms
- Easier: Pike push-ups with your feet on the floor. Harder: Wall handstand push-up negatives.
- Animation: `PK` with the feet on the `box` prop and the trunk near vertical.
- Sources: [BWF] vertical push ("Decline Pike PU"); a lead-in to [OG] wall HSPU (L5).

### `planchelean` — Planche lean (next)
- skill · level 2 · eq `mat` · shoulders chest | abs triceps forearms · flags `plank`
- Cues: Start in a push-up position, fingers turned slightly out · Lean forward until your shoulders are past your hands · Arms straight, push the floor away, and hold
- Easier: A smaller lean, or knees down. Harder: Tuck planche.
- Animation: `PU` top with the hip and shoulders moved about 15 px forward and the arms slanted back.
- Sources: [BWF] horizontal push, early to middle.

### `singleCalf` — Single-leg calf raise (next)
- str · level 1 · eq `step` · calves | — · flags `each`
- Cues: Ball of one foot on the edge of a step, a hand on the wall · Lower your heel below the step · Rise as high as you can, pause, then lower slowly
- Easier: Both feet, on a flat floor. Harder: Lower more slowly, or hold a dumbbell.
- Animation: the `calfRaise` frames on the `step` prop, with one foot lifted behind.
- Sources: [ACE].

### `jumpSquat` — Squat jump (next)
- str · level 2 · eq `none` · quads glutes | calves hams
- Cues: Squat down to a comfortable depth, arms back · Jump up, swinging your arms · Land softly and sink into the next squat
- Easier: Fast body-weight squats, rising onto your toes. Harder: Jump higher, or pause at the bottom.
- Animation: `SQ` bottom → a frame with the hip about 20 px above standing and the feet off the ground → a soft landing.
- Sources: [ACSM26] power training: fast intent, low to moderate volume. Use only in heavy weeks, 3 × 5.

### `abWheel` — Kneeling ab wheel rollout (next)
- core · level 2 · eq `wheel` *(new)* · abs | shoulders back lowback
- Cues: Kneel with the wheel under your shoulders · Roll forward slowly, keeping your back from sagging · Roll only as far as you can control, then pull back
- Easier: Forearm plank, or roll out toward a wall. Harder: A longer range, then standing rollouts.
- Animation: from `KP`-style kneeling, the hands travel forward on a small wheel (dynamic prop, like `DBS`).
- Sources: [RR] anti-extension (plank → kneeling rollout → rollout; the ab wheel replaces rings); [OG] Ab Wheel column (kneeling L5).

### `pallof` — Pallof press (next)
- band · level 1 · eq `band` · abs | shoulders glutes · flags `alt: ['sidePlank','birdDog']`
- Cues: Stand side-on to the band anchor, hands at your chest · Press your hands straight out without twisting · Hold for a moment, bring them back, then switch sides
- Easier: Stand closer to the anchor. Harder: Stand farther away, or kneel on one knee.
- Animation: `ST` with the arms pressing forward from the chest; draw the band as a line from the hands toward the viewer and down (anchored at the side).
- Sources: [RR] anti-rotation (Pallof press).

### `toesToBar` — Toes-to-bar (next)
- core · level 3 · eq `bar` · abs | forearms back shoulders quads · flags `noGround`
- Cues: Start from a dead hang, shoulders active · Lift your straight legs until your toes touch the bar · Lower slowly without swinging
- Easier: Hanging leg raises. Harder: Pause at the top, then lower more slowly.
- Animation: `hangLeg` frames carried on until the feet reach the bar line (the hips fold fully).
- Sources: [BWF] core ("Hanging Leg Raise T2B").

---

## 2. Gym and free-weight moves (18)

The gym path gets its own ladder: machines and dumbbells *(existing)* → **assisted pull-up, leg curl and leg extension** → **barbell basics** (squat, bench press, Romanian deadlift, row, overhead press) → **deadlift and heavier main lifts**.

The barbell moves use a new category `bb` ("Barbell & cables") and new equipment `barbell` and `cable`.

### `bbSquat` — Barbell back squat ★ S3
- bb · level 4 · eq `barbell` *(new)* · quads glutes | hams lowback abs · props `rack`, dynamic barbell
- Cues: Bar on your upper back, hands just outside your shoulders · Brace, then sit down between your hips until your thighs are at least level with your knees · Knees follow your toes; stand up with chest and hips rising together
- Easier: Goblet squat. Harder: Pause at the bottom, or add weight slowly.
- Safety line (in the move's notes): Set the rack's safety bars just below your lowest point.
- Animation: `SQ` with the arms holding a bar across the upper back (bar drawn as a plate circle at the shoulder, like `DBS`).
- Sources: [PHUL] lower power day; [GZCLP] tier-1 lift; [ACE].

### `bbBench` — Barbell bench press ★ S3
- bb · level 4 · eq `barbell` · chest triceps | shoulders · props `bench`, `rack`
- Cues: Eyes under the bar, feet flat, shoulder blades squeezed together · Lower the bar to your lower chest, elbows at about 45° · Press up and slightly back over your shoulders
- Easier: Dumbbell bench press. Harder: Pause on your chest, then press.
- Safety line: Use the safety bars or a spotter.
- Animation: the `BN` frames from `dbBench`, with one bar (a plate circle) instead of two dumbbells.
- Sources: [ACE] bench press; [PHUL]; [GZCLP].

### `deadlift` — Deadlift ★ S3
- bb · level 4 · eq `barbell` · hams glutes | lowback back forearms quads
- Cues: Bar over the middle of your feet, shins close to the bar · Back flat and braced, push the floor away · Stand tall, then lower the bar by pushing your hips back
- Easier: Kettlebell deadlift, or start the bar from blocks. Harder: Add weight slowly, or pause just below the knee.
- Animation: start from a deeper `RD` (knees bent more) with the bar at the floor line → `ST`.
- Sources: [PHUL] lower power day; [GZCLP]; [PPL].

### `ohp` — Overhead press ★ S3
- bb · level 4 · eq `barbell` · shoulders triceps | abs back
- Cues: Bar on your front shoulders, hands just outside them · Squeeze your glutes and brace; press straight up, moving your head back a little · Finish with the bar over the middle of your feet, arms locked
- Easier: Dumbbell shoulder press. Harder: Pause at the bottom.
- Animation: the `dbPress` frames with one bar.
- Sources: [PHUL] upper power day; [GZCLP].

### `bbRow` — Barbell row ★ S3
- bb · level 4 · eq `barbell` · back biceps | lowback forearms shoulders hams
- Cues: Hinge forward until your back is at about 45°, back flat · Pull the bar to your lower ribs, elbows back · Lower with control without standing up
- Easier: Chest-supported dumbbell row. Harder: Pause with the bar touching your body.
- Animation: the `dbRow` frames with both hands on one bar.
- Sources: [PHUL] upper power day.

### `bbRDL` — Romanian deadlift ★ S3
- bb · level 4 · eq `barbell` · hams glutes | lowback forearms back
- Cues: Stand tall holding the bar, knees softly bent · Push your hips back and slide the bar down your thighs · Stop when you feel your hamstrings stretch, then stand up squeezing your glutes
- Easier: Dumbbell Romanian deadlift. Harder: Lower more slowly, or pause below the knee.
- Animation: the `dbRDL` frames with one bar.
- Sources: [RR] hinge (bodyweight RDL); [PPL] legs.

### `bbHipThrust` — Barbell hip thrust ★ S3
- bb · level 4 · eq `barbell` · glutes hams | quads abs · props `thrustBench`
- Cues: Upper back on a bench, the bar over your hips on a pad · Drive through your heels and lift your hips until your body is level · Chin tucked; squeeze, then lower slowly
- Easier: Body-weight hip thrust. Harder: Pause at the top.
- The hip-thrust machine is the same movement. Mention it in the easier text or a note.
- Animation: the `hipThrust` frames with a bar circle at the hip. Add it to the glute-focus swap map (`GSW`) for the gym level.
- Sources: [ACE]; asked for in the plan.

### `inclineDb` — Incline dumbbell press ★ S3
- db · level 3 · eq `bench` · chest shoulders | triceps · props `incline` *(new)*
- Cues: Set the bench to a low incline, feet flat · Lower the weights beside your upper chest · Press up and slightly together
- Easier: Flat dumbbell bench press. Harder: Lower more slowly.
- Animation: `BN` rotated so the trunk sits at about 30°.
- Sources: [PHUL] upper days 1 and 4.

### `latRaise` — Lateral raise ★ S3
- db · level 2 · eq `dumbbells` · shoulders | back
- Cues: Stand tall, light weights at your sides · Raise your arms out to the sides and slightly forward, to shoulder height · Lower slowly, without swinging
- Easier: Lighter weights, or one arm at a time. Harder: Slower, with a pause at the top.
- Animation (side view): draw it in the "slightly forward" plane. The arms rise to about 80° but look shortened, so lower the upper-arm length on screen or angle the arms 30° forward. Check it with the woman figure.
- Sources: [PHUL] upper hypertrophy day.

### `cableFly` — Cable fly ★ S3
- bb · level 4 · eq `cable` *(new)* · chest | shoulders biceps · props `cable`
- Cues: Stand between the cables, one foot forward, elbows soft · Bring your hands together in front of your chest in a wide hug · Open slowly until you feel a stretch
- Easier: A lighter weight and a smaller range. Harder: Pause with your hands together.
- Animation: `ST` with a split stance; the arms sweep from behind the body (about −20°) to straight in front (about 90°), with cable lines to a tower behind.
- Sources: [PHUL] (dumbbell fly on the upper hypertrophy day).

### `facePull` — Face pull ★ S3
- bb · level 4 · eq `cable` · back shoulders | biceps · props `cable`
- Cues: Rope at face height, arms straight · Pull the rope to your face, hands ending beside your ears · Pause, then let it go back slowly
- Easier: Band pull-apart. Harder: Pause longer at your face.
- Animation: `ST` facing the tower; the hands go from arm's length to beside the head with the elbows high.
- Sources: [PPL] pull days.

### `pushdown` — Triceps push-down ★ S3
- bb · level 4 · eq `cable` · triceps | forearms abs · props `cable`
- Cues: Elbows tucked at your sides, hands on the bar · Push down until your arms are straight · Let your hands rise to chest height slowly
- Easier: A band push-down. Harder: Lower more slowly.
- Animation: `ST`; the upper arm stays fixed and the forearm goes from about 60° to 0°; a line up to the high pulley.
- Sources: [PHUL] upper hypertrophy day.

### `closePulldown` — Close-grip pull-down ★ S3
- gym · level 4 · eq `gym` · back biceps | forearms · props `pulldown`
- Cues: Palms facing each other, thighs under the pad · Pull the handle to your upper chest, elbows down and in · Let it rise slowly until your arms are long
- Easier: A lighter weight. Harder: Pause at your chest, then try chin-ups.
- Animation: the `latPulldown` frames with the hands closer together and the elbows more in front.
- Sources: [PHUL] lat pull-down.

### `assistPull` — Assisted pull-up ★ S3
- gym · level 4 · eq `gym` · back biceps | forearms shoulders · props `assist` *(new)*
- Cues: Kneel on the pad and pick more help to start · Pull your chin over the bar, chest up · Lower all the way; use less help as you get stronger
- Easier: More help, or the lat pull-down. Harder: Less help, then pull-up negatives.
- Animation: `HG` → `PT` with the knees bent on a pad that moves with the body.
- Sources: the bridge from the gym to the calisthenics pull-up ladder ([RR]).

### `legCurl` — Seated leg curl ★ S3
- gym · level 4 · eq `gym` · hams | calves · props `legcurl` *(new)*
- Cues: Pad just above your heels, thigh pad snug · Curl your heels down and under the seat · Come back slowly until your legs are almost straight
- Easier: Bridge walkouts. Harder: Lower more slowly, or one leg at a time.
- Animation: seated (like `RC`); the knees go from about 170° to 80°, and the pad follows the heel.
- Sources: [PHUL] lower days 2 and 5.

### `legExt` — Leg extension ★ S3
- gym · level 4 · eq `gym` · quads | — · props `legext` *(new)*
- Cues: Knees in line with the machine's pivot, pad on your lower shins · Straighten your legs, squeezing your thighs · Lower slowly
- Easier: A lighter weight. Harder: Pause at the top.
- Animation: seated; the knees go from 90° to about 170°.
- Sources: [PHUL] lower hypertrophy day.

### `chestSupRow` — Chest-supported row (next)
- db · level 3 · eq `bench` · back biceps | shoulders forearms · props `incline`
- Cues: Lie face down on an incline bench, weights hanging · Pull your elbows back and up, squeezing your shoulder blades · Lower until your arms are straight
- Easier: Band row. Harder: Pause at the top.
- Sources: [PHUL] (dumbbell row); easier on the lower back than `bbRow`.

### `straightPulldown` — Straight-arm pull-down (next)
- bb · level 4 · eq `cable` · back | triceps abs · props `cable`
- Cues: Face a high cable, arms straight, hips back a little · Sweep the bar down to your thighs, arms straight · Let it rise slowly to eye level
- Easier: A band version. Harder: Pause at your thighs.
- Sources: [ACE]; helps the front lever (lats with straight arms).

---

## 3. New equipment, categories and props

| Kind | Key | English label | Used by |
|---|---|---|---|
| `EQ` | `lowbar` | Low bar or rings | australianRow |
| `EQ` | `wheel` | Ab wheel | abWheel |
| `EQ` | `barbell` | Barbell and rack | bbSquat, bbBench, deadlift, ohp, bbRow, bbRDL, bbHipThrust |
| `EQ` | `cable` | Cable station | cableFly, facePull, pushdown, straightPulldown |
| `CAT` | `bb` | Barbell & cables | the barbell and cable moves |
| prop | `lowbar` | — | a bar at about y=100 on two posts |
| prop | `rack` | — | two uprights with hooks and safety bars |
| prop | barbell (dynamic) | — | a plate circle plus a short bar stub at the hands, like `DBS` |
| prop | `cable` | — | a tower behind the figure, with a pulley and a line to the hands (dynamic) |
| prop | `incline` | — | a bench with the backrest at about 30° |
| prop | `legcurl`, `legext`, `assist` | — | simple machine outlines in the style of `legpress` |
| prop | wheel (dynamic) | — | a small circle at the hands |

All labels need Persian lines in `dev/fa/dict_extra.txt` in the step that adds them.

---

## 4. Weekly templates (2–7 days)

What the evidence says:

- Train every major muscle group **at least twice a week** [WHO20] [ACSM26].
- Twice a week beats once a week when volume is the same [FREQ16]. Beyond that, frequency matters little as long as weekly volume is equal [FREQ19] [ACSM26]. So more days mainly means shorter sessions, or more total sets.
- The suggested frequencies are: beginners 2–3 days of full body; intermediates 3–4 days with splits; advanced 4–6 days [ACSM09].

The app's existing non-strength days stay the same: **C** = cardio + short core and stretch, **L** = longer cardio, **M** = stretch and recover. There is one new code, **W** = an active recovery day (mobility flow plus an easy 20–30 min walk), which counts as a session.

| Days | Split | Mon | Tue | Wed | Thu | Fri | Sat | Sun | Model |
|---|---|---|---|---|---|---|---|---|---|
| 2 (gentle) | Full body A/B | Full A | M | C | Full B | M | L | M | [WHO20] minimum; [ACSM26] twice weekly |
| 3 | Full body A/B/C | Full A | C | Full B | C | Full C | L | M | [RR] (3 × per week, a rest or skill day between); today's `WEEK` |
| 4 | Upper/lower | Upper A | Lower A | C | Upper B | Lower B | L | M | [PHUL] |
| 5 | Push/pull/legs + upper/lower | Push | Pull | Legs | C | Upper | Lower | M | PPL plus [PHUL] |
| 6 | Push/pull/legs ×2 | Push | Pull | Legs | Push | Pull | Legs | M | [PPL] |
| 7 | 6 days + recovery | Push | Pull | Legs | Push | Pull | Legs | W | [PPL] plus an easy day |

- **Heavy effort at 6–7 days:** make the first round of push/pull/legs heavy and the second round medium (the power-day and hypertrophy-day idea from [PHUL]). This keeps weekly sets near the 18–20 per muscle where gains level off [ACSM26].
- **Cardio:** the C and L days keep the season-based cardio. On 5–7-day plans, offer an optional 10–20 min easy cardio after strength, so the week can still reach 150–300 min of moderate activity [WHO20].
- **Start level** keeps its own 30-day plan. The days and effort settings apply from Beginner on, as in the plan.

### Session slots (movement patterns)

Each day type is a list of slots. Step 5 fills each slot with a move from the pool for the level.

| Day | Slots, in order |
|---|---|
| Full A | squat · horizontal push · vertical pull · hinge · core (anti-extension) |
| Full B | hinge · vertical push or dip · horizontal pull · single leg · core (anti-rotation or side) |
| Full C | single leg · push variant · pull variant · glute bridge or thrust · core or skill |
| Upper A | horizontal push · vertical pull · vertical push · horizontal pull · triceps or skill · core |
| Upper B | vertical push · horizontal pull · horizontal push variant · vertical pull variant · biceps or rear shoulder · core |
| Lower A | squat · hinge · single leg · calves · core |
| Lower B | heavy hinge · squat variant · hamstring curl or Nordic · glutes · core |
| Push | horizontal push · vertical push · dip or second press · triceps · core |
| Pull | vertical pull · horizontal pull · rear shoulder (face pull) · biceps or lever skill · core |
| Legs | squat · hinge · single leg · hamstring curl · calves · core |

### Move pools by level (existing and new ids)

| Pattern | Beginner (1) | Intermediate (2) | Advanced (3) | Gym (4) |
|---|---|---|---|---|
| Horizontal push | kneePush, inclinePush | pushUp, diamondPush, declinePush | archerPush, pseudoPlanche | bbBench, dbBench, chestPress, inclineDb, cableFly |
| Vertical push | bandOverhead, wallWalk (late) | pikePush, wallWalk | elevPike, wallHandstand | ohp, dbPress, latRaise |
| Dip | supportHold | dipNeg, dips | dips (slow) | dips, pushdown |
| Vertical pull | deadHang, scapPull | negPullUp | chinUp, pullUp | assistPull, latPulldown, closePulldown |
| Horizontal pull | tableRow, australianRow, bandRow | australianRow | australianRow (feet up), tuckFL | bbRow, seatedRow, dbRow, chestSupRow, facePull |
| Squat | wallSit, squat, bandSquat | splitSquat, jumpSquat | shrimp, pistolBox, pistol | bbSquat, legPress, dbGobletSquat, legExt |
| Hinge / hamstrings | gluteBridge, hamWalkout | singleLegBridge, hamWalkout | nordic, singleLegRDL | deadlift, bbRDL, dbRDL, legCurl, kbSwing |
| Single leg | stepUp, lunge | splitSquat, stepUp | shrimp, pistol | dbLunge, splitSquat |
| Glutes | gluteBridge, bridgeMarch | hipThrust | singleLegBridge | bbHipThrust |
| Calves | calfRaise | singleCalf | singleCalf | calfRaise (with dumbbells) |
| Core | plank, deadBug, birdDog, reverseCrunch, sidePlank | hollowRock, abWheel, pallof, hangKnee, lSit | dragonTuck, toesToBar, hangLeg, lSit | plank, pallof, abWheel, farmerCarry |
| Skill (optional) | — | crow, planchelean | tuckPlanche, skinCat, tuckFL, flagTuck | — |

**Gym from beginner to advanced:** use the effort setting to choose the move pool within the Gym level:

- **Gentle:** machines and dumbbells only (`legPress chestPress latPulldown seatedRow assistPull legCurl legExt dbPress dbGobletSquat`).
- **Medium:** adds the barbell basics (`bbSquat bbBench bbRDL bbRow ohp`) plus the cable moves.
- **Heavy:** starts each day with one or two main lifts (`bbSquat bbBench deadlift ohp`), then the accessories.

This gives a clear gym ladder without adding another level.

---

## 5. Effort levels

The RPE scale is based on reps in reserve (RIR) [RIR]:

- RPE 10 = no reps left (0 RIR)
- RPE 9 = 1 rep left
- RPE 8 = 2 left
- RPE 7 = 3 left
- RPE 5–6 = 4–6 left
- RPE 1–4 = light

Going to failure is not needed. Stopping 1–3 reps short gives similar results when volume is the same [ACSM26].

| | Gentle | Medium | Heavy |
|---|---|---|---|
| Effort (RPE / reps left) | RPE 5–6 · 4–6 left | RPE 7–8 · 2–3 left | RPE 8–9 · 1–2 left |
| Sets per move | 2 | 3 | Main lifts 4–5 · others 3 |
| Gym reps | 12–15, light | 8–12 (isolation 10–15) | Main lifts 3–6 at about 80–85% of max · accessories 6–10 |
| Calisthenics reps | 8–12 of an easier version | 5–8 on your current version; move up at 3 × 8 | 3–5 on a harder version · holds 10–20 s near your best |
| Rest, main or compound moves | 60–90 s | 90–120 s | 2–3 min (up to 5) |
| Rest, accessory and core | 45–60 s | 60–90 s | 90 s |
| Timed calisthenics circuit | Work 30–40 s / rest 30 s, 2 rounds | Work 40–45 s / rest 15–20 s, 3 rounds | Straight sets with the rests above, or 3–4 rounds of 45 s with 30 s rest |
| Weekly sets per muscle (target) | 4–8 (the health minimum) | about 10–14 | about 12–20 (no more than about 20) |
| How to progress | Add reps first | Double progression: reach the top of the range on every set, then add weight or move to the next version | Add the smallest weight step when every set hits its reps; drop 10–15% after 2–3 stalled sessions |

Where the numbers come from:

- **Loads:** strength gains need loads of about 80% of max or more; hypertrophy needs at least about 10 sets per muscle per week, with gains levelling off around 18–20 [ACSM26]. Light and heavy loads build similar muscle, and heavy loads build more maximal strength [LOAD17].
- **Rest:** core lifts need at least 2 min, and up to 5 min is fine; accessories 1–2 min; beginner circuits about 30 s [NSCA]. 3 min or more is likely better for strength and size [NSCA].
- **Calisthenics:** the [RR] scheme is 3 × 5–8 with 90 s rest (up to 3 min), moving up after 3 × 8; holds move up at 3 × 30 s.
- **Gym rep ranges:** the power days in [PHUL] use 3–5 reps and the hypertrophy days 8–12. [PPL] adds 2.5 kg to upper-body lifts and 5 kg to lower-body lifts after a successful set, and resets by 10–15% after 2–3 stalled sessions.
- **Power:** use moderate loads of 30–70% of max, moved fast, at low volume [ACSM26]. This is where `jumpSquat` fits on heavy days.

Notes for the app (step 4):

- **Pace and rest:** rest timers keep going through `pr()`, and timed holds and work through `pw()`. Show rep targets as written for gym sets; `prs()` would turn "3–6" into "4–8" on Energetic, which changes the load. Use `prs()` only for the calisthenics circuits, as now.
- **Circuits already give long rest:** in a circuit of 5–6 moves at 45 s work and 15 s rest, each muscle gets about 4–5 min before its next set. That already meets the 2–5 min advice [NSCA], so the timed circuits can stay for calisthenics even at medium effort.
- **Warm-up for heavy days:** add 2–3 lighter ramp-up sets before the first main lift (empty bar, then about 50% and 75%). This is common practice, not from a cited paper; it's included in the session lengths below.

---

## 6. Session lengths

The estimates below are for the Steady pace:

- **Warm-up:** gentle 5 min, medium 7 min, heavy 10 min (with ramp-up sets).
- **Cool-down:** 4–5 min.
- **One set:** about 3.5 s per rep plus 10–15 s to set up, then the rest.
- **Relaxed pace** (rest × 1.5) adds about 15–25%; **Energetic** (rest × 0.67) removes about 10–15%.

| Day type | Gentle | Medium | Heavy |
|---|---|---|---|
| Full body (5 moves) | about 30 min (5 × 2 sets) | about 45–50 min (5 × 3) | about 60–65 min (2 main × 4 + 3 × 3) |
| Upper or lower (6 moves) | about 35 min | about 55–60 min | about 65–75 min |
| Push, pull or legs (5–6 moves) | about 30–35 min | about 45–60 min | about 55–65 min |
| Calisthenics circuit (5–6 moves) | about 15–20 min | about 20–30 min | about 30–40 min |
| W recovery day | 25–35 min (mobility plus a walk) | same | same |

- These match the 30–75 min range in the plan and the [RR] "40–60 minutes" for its strength work.
- The app must work out and show the real total from the steps (`totS`, `fmtT`), never these estimates.

Worked example, a heavy gym upper day:

- Warm-up: 10 min.
- Bench press, 5 × 5: 5 × (30 s + 180 s rest) ≈ 17 min.
- Overhead press, 4 × 6: 4 × (35 s + 150 s) ≈ 12 min.
- Row, pull-down and face pull, 3 × 10 each: 9 × (50 s + 90 s) ≈ 21 min.
- Cool-down: 5 min.
- Total: about 65 min.

---

## 7. Summary for the next steps

- **Step 2:** the 16 ★ S2 moves, plus the new `lowbar` prop. `wheel` is only needed for `abWheel` (next). There are no new settings yet.
- **Step 3:** the 16 ★ S3 moves; the `bb` category; `barbell` and `cable` equipment; the `rack`, `cable`, `incline`, `legcurl`, `legext` and `assist` props; and the dynamic barbell.
- **Step 4:**
  - New settings `S.set.days` (2–7, default 3) and `S.set.effort` (`gentle|medium|heavy`, default `medium`), with defaults in `DEF().set`.
  - The week templates in section 4 (gentle 2-day, 3, 4, 5, 6, 7).
  - The effort table in section 5.
  - The pace rule for rep targets.
- **Step 5:** fill the slots × level pools from section 4 into real session lists, and add the set-based player.


### Step 2 notes (added 2026-12-02)

What changed from the catalog when the 16 ★ S2 moves went into `dev/next/app.html`:

- **Archer push-up:** kept the `side` flag, so users alternate sides each rep. NASM describes it the same way: the working arm bends, the other "remains relatively straight" out to the side, and you alternate on each rep, 3 × 5–10 per side **[NASM-AP]**. A side view can't show an arm that reaches out sideways at full length, so the far arm is drawn as a straight, shortened arm (the `NARM` overlay). The drawing shows one side only.
- **Tuck dragon flag:** cue 3 now reads "Lower slowly in one piece, keeping your back straight" instead of "hips straight". In the tuck version the hips are bent, but the line from the shoulders to the hips stays straight as you lower, and you rest on your shoulders, not your neck **[BM-DF]**.
- **Australian row:** drawn face-up with the head on the left, so the chest faces the bar. Because of how the figure engine works, the only way to draw a face-up figure is with the head on the left. The existing `tableRow` has its head on the right, which means it is drawn face-down. That is a fix to consider in step 7.
- **Wall sit:** the `calves` secondary muscle is kept as it was in the catalog. It is a minor helper here.


### Step 3 notes (added 2026-12-03)

What changed from the catalog when the 16 ★ S3 moves went into `dev/next/app.html`:

- **Barbell drawing:** seen from the side, the far plate is drawn behind the body (radius 21, about a 45 cm plate at the figure's scale) and the bar end sits in the near hand. This puts the deadlift bar at real plate height off the floor.
- **Props:** the catalog's single `rack` became two props: `rack` (squat rack, two posts, J-hooks and a safety bar just below the lowest bar position) and `benchrack` (the uprights at the head of the bench). One prop could not fit both, because a squat safety bar would sit across the bench-press bar path. The cable tower is `cable` (in front, for the face pull and push-down) and `cableT` (behind the body, for the fly). Also new: `incline`, `legcurl`, `legext`, `assist`.
- **Arms that move out to the side** (lateral raise, cable fly, face pull): a side view cannot show an arm pointing at the camera at full length. A small hook (`pp`, with the helper `PJ()`) now draws the side-view projection of the true arm angle, so these arms look shorter as they move out to the side. The lateral raise uses the plane 30° in front of the body ("out to the sides and slightly forward"). Experience Life only says the arms rise "parallel to the floor, but no higher" with a slight elbow bend **[EL-LR]**, so the cue keeps "to shoulder height".
- **Overhead press:** the bar starts on the front shoulders. The head moves back to let the bar pass the face, then comes forward under it, and the bar finishes "balanced over your shoulders and mid-foot" **[SL-OHP]**. At lockout the plate went above the frame, so this move gets a slightly taller view box (the new `vb` field).
- **Deadlift:** the setup follows StrongLifts and UNMC: the bar over the middle of the foot, shins touching the bar, shoulders slightly in front of the bar, and hips and shoulders rising at the same rate **[SL-DL] [UNMC-DL]**. The way down sends the hips back first ("send the hips back first then down"), so it has its own keyframe.
- **Face pull:** the rope is set at about eye height **[NASM-FP]**. NSCA describes scapular retraction, then horizontal abduction, then external rotation, ending with the rope's centre close to the face **[NSCA-FP]**. The cue "hands ending beside your ears" is kept.
- **Safety:** the catalog's safety line for the squat and bench press is now a move note (`FL.rack`): "Set the safety bars just below your lowest point, or use a spotter."
- **Other small changes:**
  - The barbell hip thrust's easier option names the hip-thrust machine.
  - The leg extension lists no helping muscles.
  - The glute-focus swap to `bbHipThrust` (`GSW`) moves to step 5. The step 3 moves are only in the library, and the gym sessions have no glute-bridge slot to swap yet.
- **Motion cards:** the lateral raise and cable fly cards ask for a front three-quarter view, because their motion goes out to the sides. A video can show that even though the drawn figure is side view only.

---

### Step 4 notes (added 2026-12-04)

What went into `dev/next/app.html` for the plan builder, and where it differs from sections 4–6:

- **Settings:** `S.set.days` (2–7, default 3) and `S.set.effort` (`gentle`, `medium` or `heavy`, default `medium`). `fix()` puts back the default if a saved value is not valid. The Start level keeps its own 30-day plan; the "Your week" panel on the Program tab only explains the choice there.
- **Week templates:** as in section 4, with one exception. At Beginner, Intermediate and Advanced, the 3-day week keeps the app's existing hand-written sessions, so people who never touch the new setting see the same plan as before. At the Gym level, the 3-day week is Full body A/B/C.
- **Filling the days:** each day type is a list of movement-pattern slots (section 4). A slot takes a move from that level's pool, turned by its offset, so A and B days differ. The second push/pull/legs round turns every pool by one more. A move is never used twice in a session; if a pool runs out, the slot falls back to a related pattern (for example triceps → dip, rear shoulder → horizontal pull). The gym pools follow effort: gentle is machines and dumbbells only, medium adds the barbell basics and the cable moves, heavy puts the deadlift first in the hinge pool. Band and dumbbell swaps and the glute focus still apply afterwards. These lists are a first fill; step 5 reviews every session.
- **Effort in the calisthenics circuits** (the circuits stay, as the plan says):
  - Gentle: one round fewer (at least 2), 10 s less work (at least 30 s), at least 30 s rest, 10 s shorter holds, "8–12 reps of an easier version".
  - Medium: the level as written.
  - Heavy: one round more (at most 4), at least 30 s rest, "3–5 slow reps of a harder version".
  - The rep text still goes through `prs()`, like before.
- **Gym days are now sets × reps with rest timers:**

  | | Gentle | Medium | Heavy |
  |---|---|---|---|
  | Sets | 3 (core 2) | 3 | first main lift 5, second 4, others 3 |
  | Reps | 12–15, light | 8–12 (isolation and core 10–15) | main 3–5 then 4–6; others 6–10; isolation 10–15 |
  | Rest, compound | 90 s | 2 min | main lifts 3 min and 2.5 min; others 2 min |
  | Rest, isolation and core | 60 s | 75 s | 90 s |
  | Warm-up | 4 min | 6 min | 6 min plus 3 ramp-up sets (very light × 8, about half × 5, about three-quarters × 3) before the first main lift |

  The main lifts are `bbSquat bbBench deadlift ohp`, and only the first two in a session count as main. Heavy 6- and 7-day weeks do the second push/pull/legs round at medium effort (section 4).
- **Change from the catalog: gentle gym sets.** Section 5 says 2 sets at gentle effort. With 2 sets, gentle gym days came out at 24–35 min, below the 40–75 min the plan asks for. Gentle now uses 3 sets of 12–15 light reps (core moves 2 sets). That fits ACSM's advice for people new to lifting (loads of an 8–12 RM) and for local muscular endurance (light to moderate loads, more than 15 reps, rests under 90 s): 12–15 light reps sit between the two **[ACSM09]**. Effort stays at 5–6 out of 10.
- **Second main lift rest:** 2.5 min instead of 3, as in the worked example in section 6 (overhead press 4 × 6 with 150 s). This keeps the heavy upper day under 75 min.
- **Frequency check:** the ACSM 2009 abstract gives 2–3 days a week for novices, 3–4 for intermediate and **4–5** for advanced training **[ACSM09]**, not 4–6 as noted in section 4. The 6- and 7-day options stay, because spreading the same weekly volume over more days changes results little **[FREQ19]**, and they repeat push/pull/legs **[PPL]** with the second round easier at heavy effort.
- **Time of one set:** a set is shown as about 10 s of setup plus 3.5 s a rep (twice that for one-side-at-a-time moves). This estimate does not follow the pace setting, because changing the reps would change the load (section 5). Rests (`pr()`) and holds (`pw()`) do follow pace, and every total comes from the steps.
- **Recovery day (7-day week):** the existing mobility flow plus an easy 20–30 min walk, logged as mobility. On 5–7-day weeks, strength days suggest an optional 10–20 min of easy cardio afterwards **[WHO20]**.
- **Measured strength-day lengths at Steady pace** (all levels, day counts and weeks, from `dev/next/check_plan.py`):
  - calisthenics: gentle 13–18 min, medium 13–24 min, heavy 14–36 min;
  - gym: gentle 38–48 min, medium 46–56 min, heavy 46–74 min.
  - Relaxed pace makes the rests longer, so heavy gym days can run past 75 min there.


### Step 5 notes (added 2026-12-05)

How the sessions were reviewed, what changed, and why:

- **Review method:** every strength day was listed for each level × days per week × effort, with the glute focus on and off (a test-only page that calls `plan()`). Weak picks were fixed in the move pools, so the slot engine from step 4 stays as it is. No hand-written override lists were needed.
- **Beginner pull days** had two rows: the empty rear-shoulder slot fell back to rows. That slot is now the bird dog (back extensors, with the upper back helping).
  - Pull A: dead hang, table row, bird dog, scapular pull-up, dead bug.
  - Pull B: scapular pull-up, Australian row, bird dog, dead hang, reverse crunch.
- **Intermediate:**
  - The table row is the Beginner rung, so it is out of the Intermediate pools and out of the two hand-written 3-day sessions. The Australian row replaces it, as in the row ladder [RR].
  - Vertical pull is the pull-up negative only. The scapular pull-up moves to the shoulder-blade slot, and the "biceps or lever skill" slot is a dead hang for grip, because Intermediate has no biceps move without equipment.
  - Known limit: at 6–7 days, Pull A and Pull B differ only in the core move. The Intermediate set of pulling moves is small.
- **Advanced:**
  - The biceps or lever slot is the chin-up, then skin the cat. Upper B no longer has both chin-ups and pull-ups.
  - The 3-day Skills day uses the next rungs: crow → tuck planche, hollow hold → hollow rock.
- **Gym, gentle effort:**
  - The kettlebell swing is out. It is a fast, swinging move that the app rates Advanced (level 3), and gentle effort is machines and dumbbells. The seated leg curl takes its slot; section 4 lists the leg curl under hinge and hamstrings.
  - The face pull is the rear-shoulder move, so the pull day no longer has two rows. It is a light cable move; NASM suggests 3 × 12–15 "for postural muscle development and shoulder health" [NASM-FP]. That matches gentle's 12–15 light reps.
- **Gym, medium effort:**
  - The "dip or second press" slot is dips, then the cable fly. Push B had two triceps isolation moves before.
  - The pull-down order is lat pull-down, close-grip pull-down, assisted pull-up, so the close-grip version now shows up.
- **Gym, heavy effort:** the pull day starts with the deadlift, as in [PPL]. A new `dl` slot exists only in the heavy pool and is skipped everywhere else. The deadlift comes once a week, and the legs days use the Romanian deadlift.
- **Glute focus at the gym:**
  - Calf raise → hip thrust at gentle effort, or barbell hip thrust at medium and heavy.
  - Glute bridge and hip thrust → barbell hip thrust at medium and heavy.
  - Why: in 13 trained women using 10-rep-max loads, the barbell hip thrust gave much more gluteus maximus activity than the back squat (upper glutes, mean 69.5% vs 29.4%) [HT15]. This is muscle activity, not a long-term training study.
- **Set-aware player:**
  - A rep set, or a ramp-up set, counts up and waits for "Set done". Then the rest timer runs (it follows the pace setting) and moves on by itself.
  - Timed holds (planks) still count down.
  - The set estimate only fills the progress bar and the time left.
- **Weight field:**
  - It is optional, in kg or lb, and shown on work sets only.
  - It is filled in from the previous set of the same move, or else from the last session ("From your last session").
  - The log entry keeps the top weight per move (`w`, `wu`). This supports the double progression in section 5: add weight when every set reaches the top of the range [PPL] [ACSM26].
  - Logged minutes for a gym session are the real time from start to finish, because sets now take as long as they take.
- **History:** old log entries have no `w`. They show as before, and `fix()` adds `wt: {}` and `set.wu: 'kg'` to old saved data.
- **Measured strength-day lengths at Steady pace** after these changes (`dev/next/check_plan.py`):
  - calisthenics: gentle 13–18 min, medium 13–24 min, heavy 14–36 min;
  - gym: gentle 37–48 min, medium 46–56 min, heavy 46–74 min.

## Sources

- **[RR]** r/bodyweightfitness, *Recommended Routine*: structure, 3 × 5–8, rest, the move-up rule and 3 × per week. https://redditbwf.github.io/wiki/recommended_routine.html
  - The progression ladders as transcribed by Liftosaur (a third-party copy of the wiki): https://www.liftosaur.com/programs/recommended-routine
- **[OG]** Steven Low, *Overcoming Gravity*, 2nd ed., exercise charts (levels by skill). https://www.calisthenics-101.co.uk/wp-content/uploads/2020/05/Overcoming-Gravity-2nd-Edition-Exercise-Charts.pdf
- **[BWF]** *Bodyweight Fitness Progressions*, v5.4 (2019). https://www.calisthenics-101.co.uk/wp-content/uploads/2020/05/Bodyweight-Fitness-Progressions-Version-5.4.pdf
- **[ACSM26]** Currier BS, …, Phillips SM. *ACSM position stand. Resistance training prescription for muscle function, hypertrophy, and physical performance in healthy adults: an overview of reviews.* Med Sci Sports Exerc 2026. doi:10.1249/MSS.0000000000003897.
  - The paper itself and ACSM's page (https://acsm.org/resistance-training-guidelines-update-2026/) could not be read this run, so the figures come from two summaries: https://www.physiotutors.com/acsm-resistance-training-guidelines/ and https://nfpt.com/beyond-the-guidelines-what-the-2026-acsm-position-stand-gets-right-and-what-it-changes-for-personal-trainers/
  - The summaries give different volume and issue numbers, and disagree on reps in reserve (2–3 vs 1–2). These notes use 1–3.
- **[ACSM09]** ACSM. *Progression models in resistance training for healthy adults.* Med Sci Sports Exerc 2009;41(3):687–708. https://pubmed.ncbi.nlm.nih.gov/19204579/
  - Cited for its frequency guidance. Re-read on 2026-12-04: the abstract gives novice 2–3, intermediate 3–4 and advanced 4–5 days a week; loads of an 8–12 RM for novices; light to moderate loads (40–60% of 1 RM) for more than 15 reps with rests under 90 s for local muscular endurance; and 3–5 min rests for heavy loads (1–6 RM).
- **[NSCA]** Mortara AJ. *How to Manipulate Rest Intervals to Maximize Strength Training Effectiveness.* NSCA Personal Training Quarterly 10.1 (2023). https://www.nsca.com/contentassets/fb8a7be6eb174934bb8844703c4de4cc/ptq-10.1.3-how-to-manipulate-rest-intervals-to-maixmize-strength-training-effectiveness.pdf
- **[RIR]** Helms ER, Cronin J, Storey A, Zourdos MC. *Application of the repetitions in reserve-based rating of perceived exertion scale for resistance training.* Strength Cond J 2016;38(4):42–49. https://core.ac.uk/download/85256189.pdf
  - The original scale is Zourdos et al. 2016: https://openrepository.aut.ac.nz/items/efef3b25-6701-4fb5-bb82-55fcd2a26027/full
- **[FREQ16]** Schoenfeld BJ, Ogborn D, Krieger JW. *Effects of resistance training frequency on measures of muscle hypertrophy: a systematic review and meta-analysis.* Sports Med 2016;46(11):1689–97. https://pubmed.ncbi.nlm.nih.gov/27102172/
- **[FREQ19]** Schoenfeld BJ, Grgic J, Krieger J. *Resistance training frequency and skeletal muscle hypertrophy: a review of available evidence.* J Sci Med Sport 2019;22(3):361–70. https://pubmed.ncbi.nlm.nih.gov/30236847/
- **[LOAD17]** Schoenfeld BJ, Grgic J, Ogborn D, Krieger JW. *Strength and hypertrophy adaptations between low- vs. high-load resistance training: a systematic review and meta-analysis.* J Strength Cond Res 2017;31(12):3508–23. https://pubmed.ncbi.nlm.nih.gov/28834797/
  - The page was blocked this run. This note gives the paper's published main finding.
- **[WHO20]** Bull FC et al. *World Health Organization 2020 guidelines on physical activity and sedentary behaviour.* Br J Sports Med 2020;54:1451–62. https://bjsm.bmj.com/content/54/24/1451
  - Adults: 150–300 min of moderate (or 75–150 min of vigorous) aerobic activity a week, plus muscle-strengthening for all major muscle groups on 2 or more days. The page was blocked this run; these are the guideline's published headline figures.
  - Also see https://www.emro.who.int/health-education/physical-activity/recommended-levels-of-physical-activity-for-health.html
- **[PHUL]** StrengthLog, *PHUL workout routine*: the 4-day upper/lower split, exercises, sets × reps and rest. https://www.strengthlog.com/phul-workout-routine/
- **[PPL]** Lift Vault, *Metallicadpa (Reddit) 6-day PPL*: the schedule, 5 × 5 / 5+ main lifts, and progression and reset rules. https://liftvault.com/programs/bodybuilding/metallicadpa-ppl/
- **[GZCLP]** The Fitness Wiki, *GZCLP*: a tiered full-body linear progression (T1 heavy, T2 moderate, T3 light), used as the model for heavy full-body gym days. https://thefitness.wiki/routines/gzclp/
  - Not opened this run.
- **[ACE]** American Council on Exercise, *Exercise Library*: technique references for the floor and gym moves; for example, bench press https://www.acefitness.org/resources/everyone/exercise-library/17/bench-press/ and push-up https://www.acefitness.org/resources/everyone/exercise-library/1/push-up
  - The cues in these notes are written in the app's own words, following standard coaching points.
- **[NASM-AP]** NASM Exercise Library, *Archer Push-Up*: setup, the bent and straight arms, alternating sides, 3 × 5–10 per side. https://www.nasm.org/resource-center/exercise-library/archer-push-up
- **[BM-DF]** Breaking Muscle, *Enter the Dragon Flag: 4 Simple Progressions for Success*: a straight line through the hips and legs as you lower, support on the shoulders and not the neck, eccentrics first, then bent-leg variations. https://breakingmuscle.com/learn/enter-the-dragon-flag-4-simple-progressions-for-success
- **[SL-DL]** StrongLifts, *How to Deadlift with Proper Form*: the bar over mid-foot, shins touching the bar, shoulder blades over the bar, and the way down (hips back first). https://stronglifts.com/deadlift/
- **[SL-OHP]** StrongLifts, *How to Overhead Press with Proper Form*: the bar on the front shoulders, leaning back so the head clears the bar, and the bar finishing "balanced over your shoulders and mid-foot". https://stronglifts.com/overhead-press/
- **[UNMC-DL]** University of Nebraska Medical Center, Center for Healthy Living, *deadlift video transcript*: shoulders slightly in front of the bar, hips and shoulders rising at the same rate, and "send the hips back first then down". https://www.unmc.edu/cfhl/_documents/deadlift_video_transcript.txt
- **[NSCA-FP]** NSCA Kinetic Select, *Face Pull (Machine)*: the sequence (scapular retraction, horizontal abduction, external rotation) and the rope finishing close to the face. https://www.nsca.com/education/articles/kinetic-select/face-pull-machine
- **[NASM-FP]** NASM Exercise Library, *Face Pull*: the rope at about eye height, the elbows driving back, knees slightly bent. https://www.nasm.org/resource-center/exercise-library/face-pull
  - Re-read on 2026-12-05: the main movers are the rear deltoid and rhomboids; use a weight that allows controlled movement "without momentum dominance"; "3 sets of 12-15 repetitions" for posture and shoulder health.
- **[EL-LR]** Experience Life, *Break It Down: The Lateral Raise*: the arms rise to parallel with the floor "but no higher", with a slight elbow bend. https://experiencelife.lifetime.life/article/break-it-down-the-lateral-raise/
- **[HT15]** Contreras B, et al. *A comparison of gluteus maximus, biceps femoris, and vastus lateralis electromyographic activity in the back squat and barbell hip thrust exercises.* J Appl Biomech 2015;31(6):452–8. https://pubmed.ncbi.nlm.nih.gov/26214739/
  - 13 trained women, estimated 10 RM loads. The hip thrust gave more upper gluteus maximus activity (mean 69.5% vs 29.4%), lower gluteus maximus (86.8% vs 45.4%) and biceps femoris (40.8% vs 14.9%) than the back squat; vastus lateralis did not differ. The authors say long-term studies are needed.
